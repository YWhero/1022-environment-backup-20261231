#!/usr/bin/env python3
"""Restore the 1022 snapshot into a NEW directory. Python 3.9+, Git 2.30+."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent

def inventory(name):
    with gzip.open(HERE / 'inventory' / (name + '.json.gz'), 'rt') as stream:
        return json.load(stream)

def git(repo, *args, data=None):
    return subprocess.check_output(['git', '-C', str(repo), *args], input=data)

def safe(root, rel):
    p = PurePosixPath(rel)
    if p.is_absolute() or '..' in p.parts or '.git' in p.parts:
        raise ValueError('Unexpected archive path ' + rel)
    return root.joinpath(*p.parts)

class Objects:
    def __init__(self, repo):
        self.proc = subprocess.Popen(['git','-C', str(repo),'cat-file','--batch'],
                                     stdin=subprocess.PIPE,stdout=subprocess.PIPE)

    def get(self, key):
        self.proc.stdin.write(key.encode() + b'\n')
        self.proc.stdin.flush()
        header = self.proc.stdout.readline().split()
        if len(header) != 3:
            raise ValueError('Missing object ' + key)
        data = self.proc.stdout.read(int(header[2]))
        if self.proc.stdout.read(1) != b'\n':
            raise ValueError('Invalid object framing')
        return data

    def close(self):
        self.proc.stdin.close()
        self.proc.wait()

def unpack(pool):
    subprocess.run(['git','init','--bare','-q',str(pool)],check=True)
    for directory in sorted(HERE.glob('objects*')):
        if not directory.is_dir():
            continue
        parts = sorted(directory.glob('part-*'))
        if not parts:
            continue
        proc = subprocess.Popen(['git','-C',str(pool),'index-pack','--stdin'],
                                stdin=subprocess.PIPE,stdout=subprocess.DEVNULL)
        for part in parts:
            with part.open('rb') as stream:
                shutil.copyfileobj(stream,proc.stdin,1024*1024)
        proc.stdin.close()
        if proc.wait():
            raise ValueError('Invalid Git pack in ' + directory.name)

def verify_checksums():
    for line in (HERE/'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        h = hashlib.sha256()
        with safe(HERE, name).open('rb') as stream:
            for block in iter(lambda: stream.read(1024*1024),b''):
                h.update(block)
        if h.hexdigest() != digest:
            raise ValueError('Checksum mismatch ' + name)

def set_refs(repo, refs):
    if refs:
        commands = ''.join('update '+name+' '+sha+'\n' for name,sha in refs.items())
        git(repo,'update-ref','--stdin',data=commands.encode())

def run(args, dest):
    repos = json.loads((HERE/'repositories.json').read_text())
    files = inventory('files')
    indexes = inventory('git-index')
    replacements = inventory('tree-replacements')
    gaps = inventory('git-omissions')
    pool = dest/'.1022-objects.git'
    unpack(pool)
    db = Objects(pool)
    try:
        known = set(git(pool,'cat-file','--batch-all-objects','--batch-check=%(objectname)').decode().splitlines())
        for path, (sha, mode, timestamp) in files.items():
            safe(dest,path)
            if sha not in known:
                raise ValueError('Missing file object ' + path)
        for path, repo in repos.items():
            if any(sha not in known for sha in repo['refs'].values()):
                raise ValueError('Missing ref in ' + path)
            for tree in replacements.get(path,{}).values():
                if tree not in known:
                    raise ValueError('Missing filtered tree in ' + path)
        if args.verify:
            print('Verified',len(files),'paths,',len(repos),'Git worktrees and',len(known),'unique objects.')
            return
        prefix = args.only.strip('/') if args.only else ''
        def selected(path):
            path=path.strip('/')
            return not prefix or path==prefix or path.startswith(prefix+'/')
        directories = {path: mode for path, mode in inventory('directories').items()
                       if selected(path)}
        for path in directories:
            safe(dest,path).mkdir(parents=True,exist_ok=True)
        links=[]
        for path,(sha,mode,timestamp) in files.items():
            if not selected(path):
                continue
            out=safe(dest,path)
            out.parent.mkdir(parents=True,exist_ok=True)
            if mode==0o120000:
                links.append((out,db.get(sha)))
                continue
            out.write_bytes(db.get(sha))
            out.chmod(mode & 0o777)
            if timestamp:
                os.utime(out,ns=(timestamp,timestamp))
        for path, info in repos.items():
            if not selected(path):
                continue
            r=safe(dest,path.lstrip('/'))
            subprocess.run(['git','init','-q',str(r)],check=True)
            gd=r/'.git'
            (gd/'objects/info/alternates').write_text(os.path.relpath(pool/'objects',gd/'objects')+'\n')
            if info['shallow']:
                (gd/'shallow').write_text('\n'.join(info['shallow'])+'\n')
            for remote,url in info['remotes'].items():
                git(r,'remote','add',remote,url)
            if info['symbolic']:
                git(r,'symbolic-ref','HEAD',info['symbolic'])
            set_refs(r,info['refs'])
            set_refs(r,info.get('remote_refs',{}))
            for name,value in info.get('branch_config',{}).items():
                git(r,'config',name,value)
            if not info['symbolic'] and info.get('head'):
                git(r,'update-ref','--no-deref','HEAD',info['head'])
            set_refs(r,{'refs/replace/'+old:new for old,new in replacements.get(path,{}).items()})
            entries=[]
            for mode,sha,stage,name in indexes[path]:
                filtered=gaps[path].get(sha,sha) if mode!='160000' else sha
                if filtered:
                    entries.append((mode+' '+filtered+' '+stage+'\t').encode()+os.fsencode(name)+b'\0')
            git(r,'update-index','-z','--index-info',data=b''.join(entries))
            if info.get('stash'):
                # Restore the stash stack, oldest first.
                git(r,'update-ref','-d','refs/stash')
                for index, sha in enumerate(reversed(info['stash'])):
                    git(r,'-c','user.name=1022 backup','-c','user.email=backup@localhost',
                        'update-ref','--create-reflog','-m','Restored stash '+str(index),'refs/stash',sha)
        # Materialize links after all regular files. Absolute links retain their source targets.
        for out,target in links:
            if os.path.lexists(out):
                raise ValueError('Unexpected symlink collision '+str(out))
            out.symlink_to(os.fsdecode(target))
        # Apply recorded permissions after the files and Git indexes have been written.
        for path in sorted(directories, key=lambda name: name.count('/'), reverse=True):
            safe(dest,path).chmod(directories[path] & 0o777)
        print('Restored to',dest)
    finally:
        db.close()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',nargs='?',type=Path)
    parser.add_argument('--only',help='absolute source subtree, e.g. /home/robotis/ai_worker')
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    verify_checksums()
    if args.verify:
        with tempfile.TemporaryDirectory() as temp:
            run(args,Path(temp))
    elif args.destination:
        dest=args.destination.absolute()
        dest.mkdir(parents=True,exist_ok=False)
        run(args,dest)
    else:
        parser.error('Supply a new destination or --verify.')
if __name__=='__main__':
    main()
