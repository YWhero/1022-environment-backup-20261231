# 1022 운영·실험 환경 백업

`ffw-SNPR48A1022`에서 2026-12-31 UTC에 수집한 운영 환경과 `robotis-replica-lab` 실험 환경입니다. 수집 당시의 로컬 브랜치, Git 인덱스, 디스크에 있던 수정본·미추적 파일, 설정과 운영 기록을 담았습니다.

| 내용 | 위치 |
| --- | --- |
| 운영·실험 Nav2, 지도, bringup, 미션 | [운영 설정](settings/production/) · [실험 설정](settings/experiment/) |
| Zenoh, Netplan, NetworkManager, 카메라, 센서 | [통신](settings/network/) · [ZED 보정](settings/camera/) · [udev](settings/devices/) |
| 문제 원인, 시도한 조치, 최적화와 결과 | [실험 변경일지](records/CHANGELOG.lab.txt) · [현장 작업 보고](records/1022_work_report_20260928_20261030.md) · [페이퍼타월 미션 보고](records/REPORT.md) |
| 복제한 물병 RL, 실험 브랜치, 이관본의 복원 검증 | [실험 백업 대조 결과](records/REPLICA_BACKUP_AUDIT.md) |
| 모델·데이터셋 저장 위치 | [원격 저장소와 로컬 경로](MODEL_DATASET_LOCATIONS.md) |
| 작업 디렉터리별 로컬 브랜치와 원본 커밋 | [Git 목록](repositories.json) |

## 복원

작업 디렉터리 50개에 있는 로컬 브랜치 58개를 경로별로 기록했습니다. 같은 이름의 브랜치가 여러 복제본에 있으면 각각 집계합니다. 파일 색인에는 52,174개 경로가 있습니다. 백업을 내려받은 뒤 Python 3.9 이상과 Git이 있는 시스템에서 실행합니다.

```bash
python3 restore.py --verify
python3 restore.py /tmp/1022-restored
```

특정 작업공간만 복원할 수도 있습니다. 지정한 새 디렉터리 아래에 원래 경로가 재현됩니다.

```bash
python3 restore.py --only /home/robotis/ai_worker /tmp/1022-worker
git -C /tmp/1022-worker/home/robotis/ai_worker branch -vv
```

복원 루트의 `.1022-objects.git`에는 각 복제본이 공유하는 Git 객체가 있습니다. 작업 디렉터리와 함께 보관하세요. 작업트리와 Git 인덱스를 따로 복원하므로 스테이징한 변경과 디스크에만 있던 변경을 구별할 수 있습니다. 절대 심볼릭 링크는 기록 당시의 위치를 가리킵니다.

## 포함 범위와 복원 한계

- 컨테이너 25개의 이미지 식별자, 마운트, 환경·네트워크 설정과 선별한 설치 설정·변경 파일은 복원 후 `captured-host/runtime/`에 있습니다. 컨테이너 이미지와 OS 디스크 이미지는 별도로 확보해야 합니다.
- 모델 가중치, 학습·녹화 데이터, 원시 주행 추적과 인증 비밀값은 제외 대상입니다. 지도, 보정 파일, 도킹 기준은 포함합니다.
- 제외된 자료를 참조하는 과거 Git 트리에는 로컬 `refs/replace`를 적용합니다. 브랜치와 커밋 ID는 원본과 같고, 일반 Git 조회·체크아웃에서는 해당 경로를 생략하거나 비밀값을 가립니다. `git fsck --full`이나 원본 이력을 직접 재푸시하는 작업에는 제외한 객체가 필요할 수 있습니다. 백업 무결성은 [SHA-256 목록](SHA256SUMS)과 복원 도구로 검증할 수 있습니다.
- NetworkManager 프로필은 비밀값을 제거한 키파일로 수록했습니다. 선별한 ZIP·tar 자료는 검사한 구성 파일을 `.contents` 아래에 보존했습니다. 일부 대형 설치 실행 파일, 읽기 권한이 없는 Hugging Face 엔드포인트 설정 등은 [읽기 제한 목록](inventory/read-errors.json.gz)에 기록했습니다.
- 연결된 Git 작업트리는 독립 작업 디렉터리로 복원합니다. 파일 소유자·ACL과 실행 중인 프로세스 상태는 복원 범위 밖입니다. 실제 기동에는 해당 호스트의 장치·주소·비밀값 설정이 필요합니다.
