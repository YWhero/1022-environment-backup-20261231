# 1022 실험 환경과 복제한 물병 RL 백업 대조

2026년 12월 31일 UTC에 1022의 실험 작업공간, 실험 컨테이너 8개, 물병 RL용 SSD를 공개 백업과 대조했다. 실험 Cyclo와 AI Worker 모두 작업트리, 로컬 브랜치, 인덱스, 디스크에 남은 수정본을 경로별로 복원할 수 있다.

| 실험 작업트리 | 체크아웃한 로컬 브랜치 | 커밋 |
| --- | --- | --- |
| `/home/robotis/robotis-replica-lab/cyclo_intelligence` | `experiment/1022-production-copy` | `180719063af5efd473828ae581f8c8bf559092de` |
| `/home/robotis/robotis-replica-lab/ai_worker` | `experiment/1022-production-copy` | `463b9079950e133e724069aee92b498baee03bc4` |

전체 저장소 파일 색인은 51,050개에서 52,174개 경로로 늘었다. 원래 없던 파일과 보관본이 달랐던 파일을 합해 1,643개 경로를 추가·갱신했다. 실험 경로 아래에서 조사한 파일·링크 중 16,512개는 기기의 내용 및 모드와 일치했다. 공개용으로 가공한 16개에는 인증 정보가 들어간 구성, 출력·첨부를 제거한 노트북, 수정된 체크섬이 포함된다. 2,032개는 아래 제외 범위에 해당한다. 압축에서 선별해 복구한 파일과 컨테이너에서 읽어 온 파일은 이 기기 경로 집계와 별도다. [경로 수와 차이 목록](../inventory/replica-audit.json.gz)

## 복제해 온 RL

| 기능 | 원래 경로 또는 확인 범위 |
| --- | --- |
| Stage 1 RL 토큰 학습, Stage 2 리플레이 준비, actor·critic 학습 | `cyclo_intelligence/cyclo_brain/algorithm/rl/`, `cyclo_intelligence/cyclo_brain/model/mlp/` |
| GR00T 런타임, 리플레이·critic 연동 및 위험 감시 | `cyclo_intelligence/cyclo_brain/policy/groot/runtime/`, `cyclo_intelligence/docker/supervisor_api/` |
| RL Canvas와 학습 작업 실행 | `cyclo_intelligence/orchestrator/ui/src/features/offlineRL/`, `runtime/bottle_jobs.py`, `runtime/control.py`, `docker/supervisor_api/replica_bottle_job.py` |
| 물병 작업 순서와 시작 조건 | 실험 Cyclo의 `docker/workspace/bt/trees/refilling_bottles*.xml` 10개 |
| SSD 학습 구성 | `training_request.json` 54개, `request.json` 2개, `selected_seed.json` 1개 |
| 시뮬레이터 보조 자료 | 복제된 LIBERO의 BDDL 작업 정의, 예제 노트북, SimplerEnv의 물체 설정과 라이선스 등 141개 경로 추가 |

[RL 파일별 색인](../inventory/replica-rl-files.json.gz)은 실험 Cyclo 220개, 별도 LeRobot 소스 트리 17개, 호스트 실행 코드 2개, SSD 설정 57개의 원래 경로와 Git blob ID를 담는다. 다른 공용 모듈과 하위 저장소는 [전체 파일 색인](../inventory/files.json.gz)에 있다. [실행별 설정](../inventory/rl-run-settings.json.gz)에는 113개 매니페스트·실행 기록에서 추출한 차원, 카메라·관절 입력, 학습 단계, 리플레이 시간 간격 등 해당 기록에 있는 설정이 담겨 있다. [모델과 데이터셋 위치](../MODEL_DATASET_LOCATIONS.md)

## 미션 이관본과 실행 설정

12월 29일의 `backups/transfer-20261229/repository`가 지정하는 6,713개 경로 중 이전 백업에서 빠졌던 37개를 보완했다. 런타임 tar 파일, 고정 도킹 기준 이미지, 브라우저 코덱 등이 여기에 포함된다. 기존에 원본과 달랐던 134개 중 132개를 원본 내용으로 되돌렸다. `lab/compose.private.json`과 `lab/lerobot_source/cyclo_brain/policy/groot/Isaac-GR00T/ATTRIBUTIONS.md`는 공개용 값을 사용하며 이관본 내부 체크섬도 이에 맞췄다.

실험 컨테이너에서 nginx 배포본, 설치된 ROS 패키지, LiDAR 코드, ROS가 생성한 launch 파라미터 등을 대조해 356개 변경 경로를 보완했다. 복원 후 `captured-host/runtime/containers/`에서 컨테이너별로 볼 수 있다. Zenoh, 네트워크, Nav2, 지도, 카메라 보정, udev, 센서 설정과 미션 자료는 [설정](../settings/)에, 문제와 최적화 과정은 [실험 변경일지](CHANGELOG.lab.txt)와 [보고서](REPORT.md)에 있다.

실험 AI Worker 아래의 `docker/workspace/right-arm-1022-review/source`는 아직 첫 커밋이 없고 파일 136개가 Git 인덱스에 올라가 있었다. 이 인덱스와 운영측 대응 복제본의 인덱스도 보존했다. 첫 커밋이 없는 작업트리도 원래의 독립 Git 저장소로 복원한다.

## 복원과 확인

아래 명령은 각각 새 디렉터리를 만든다. 전체 백업을 한 번에 복원하면 실험 작업공간과 SSD의 학습 요청 파일, 컨테이너 기록을 한 디렉터리 아래에서 확인할 수 있다.

```bash
python3 restore.py --verify
python3 restore.py /tmp/1022-full
python3 /tmp/1022-full/home/robotis/robotis-replica-lab/backups/transfer-20261229/repository/restore.py verify
```

실험 작업공간만 복원하려면 다음 명령을 사용한다.

```bash
python3 restore.py --only /home/robotis/robotis-replica-lab /tmp/1022-lab
git -C /tmp/1022-lab/home/robotis/robotis-replica-lab/cyclo_intelligence branch -vv
git -C /tmp/1022-lab/home/robotis/robotis-replica-lab/ai_worker branch -vv
```

## 별도로 준비할 항목

- 모델 가중치, 학습·평가 샘플, 리플레이 전이, ROS 녹화, 시뮬레이터의 외부 물체 메시·텍스처와 배포 데이터는 원래 저장 위치와 상위 프로젝트를 참조한다. 모델과 리플레이를 필요로 하는 추론·이어 학습에는 원본 자료가 필요하다.
- 로컬에 Git LFS 포인터로 있던 공급사 휠 파일 9개는 포인터를 보존했다. 해당 파일을 설치하려면 공급사의 LFS 객체가 필요하다. 과거 도킹 tar의 실행·설정 자료는 `.contents/`에서도 복원할 수 있다. 원시 캡처, 중복 Git 번들, 대형 AppImage는 별도다.
- 인증값, 호스트에서 읽을 수 없었던 Hugging Face 엔드포인트 파일과 인증 캐시는 제외했다. Canvas의 `.canvas_replay`는 컨테이너를 통해 목록을 확인했다. 26회 실행의 계획·결과와 샘플, 단계 이벤트 등 재생 기록이다.
- 컨테이너 이미지 ID와 마운트 설정을 기록했다. 이미지 본체, OS, 장치 연결, 파일 소유자·ACL과 인증값은 새 호스트에 준비해야 한다. 복원 검증 범위는 파일·브랜치·미션 구성이다. 실물 주행과 GPU 학습은 실행하지 않았다.
