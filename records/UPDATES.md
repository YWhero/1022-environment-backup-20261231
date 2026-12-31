# 후속 이슈 및 수정 이력

KST는 수집 시각이다. 변경 기록 본문의 시각은 작업 시각, 도킹 디렉터리명의 Z 시각은 UTC다. 진단에 표시된 오류는 관측된 증상이다. 원인·해결 여부는 후속 변경 기록과 검증 결과를 따른다.

## 변경 기록 · 2026-12-31 KST [실험 UI 접속] Cyclo feature-demo-prep 1807190 복제 환경. README.txt에 새 실험망 노트북에서 SSH 로그인과 동시에 로컬 127.0.0.1:27080을 1022의 127.0.0.1:17080으로 전달하는 명령을 추가했다. lab의 start와 ui 출력에 노트북 주소를 표시하며 ui는 로그인 명령도 출력한다. 기존 SSH 포워딩과 UI를 사용한다. ./lab ui 실행, 문서와 CLI의 SSH 명령 일치 및 ssh -G의 로컬 포워딩 설정, 1022에서 UI와 /api/health HTTP 200 및 노트북 Origin으로 ROS WebSocket 101을 확인했다. 새 노트북에서의 SSH 로그인과 브라우저 표시는 현장 확인 대상이다.

2026-12-31T18:59:34+09:00


2026-12-31T18:54:29+09:00 [페이퍼타월] 1022 인계 정리. Cyclo feature-demo-prep 180719063af5 및 LeRobot 보조 소스 main 9d6fa54849fe 기준. 호스트 cyclo_intelligence/orchestrator/ui/replica-build/static/js 및 static/css에서 현재 manifest/entrypoints와 고지에 속하지 않는 옛 정적 자산 136개(152028824 bytes), lerobot_source/orchestrator/ui/node_modules(606908416 allocated bytes) 정리. 개별 파일 목록은 ~/Documents/1222_mission-cleanup-review-20261231/generated-files.tsv. 현재 index·manifest·모든 현행 자산/고지와 보조 package.json·package-lock.json의 정리 전후 SHA256 일치 확인. 배포 호스트 소스만 변경, 기존 Docker 이미지·실기체 실행·기록·모델 및 12/29 복원본은 보존.

## 도킹 진단 · 20261231T051536.471696Z_target_papercore_f0c555

2026-12-31T14:16:05+09:00

Docking feedback unavailable: ViSP inconsistent with tabletop: 398 edge sites, 6.72px RMS
ViSP inconsistent with tabletop: 399 edge sites, 6.97px RMS
ViSP inconsistent with tabletop: 398 edge sites, 8.18px RMS
ViSP inconsistent with tabletop: 398 edge sites, 7.67px RMS
ViSP inconsistent with tabletop: 398 edge sites, 8.88px RMS
ViSP inconsistent with tabletop: 398 edge sites, 8.31px RMS
ViSP inconsistent with tabletop: 398 edge sites, 8.27px RMS
ViSP inconsistent with tabletop: 398 edge sites, 8.86px RMS
ViSP inconsistent with tabletop: 398 edge sites, 8.34px RMS
ViSP inconsistent with tabletop: 398 edge sites, 6.50px RMS
ViSP inconsistent with tabletop: 398 edge sites, 6.72px RMS

[수집 파일](updates/files/09b39c824291e198/cyclo_intelligence/docker/workspace/logs/table_docking/20261231T051536.471696Z_target_papercore_f0c555/report.json)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/endpoint_collection.py

2026-12-31T12:33:25+09:00

내용 변경 관측 · SHA256 0a78569cacfe8d2aa8cdc27d634b84efbaf43f091708af508d26fbdd0d9c319c

[수집 파일](updates/files/0a78569cacfe8d2a/cyclo_intelligence/docker/supervisor_api/endpoint_collection.py)

## 변경 기록 · 2026-12-31 KST [물병 RL] 실험 Cyclo feature-demo-prep 1807190 기반. 12:29 KST Endpoint Preview가 409를 반복. 실험 bt_node down 및 /bt/status 발행자 0, 직전 목표 자세 Capture 200 확인. cyclo_intelligence/docker/supervisor_api/endpoint_collection.py에서 Capture와 무이동 Preview가 최신 SG2 관절 피드백 조회를 공유하도록 변경. 실행 전 및 이동 중에는 기존 제어권·녹화·BT 검사를 유지하고 BT 상태 미수신을 실행 중 메시지와 구분. 같은 디렉터리 test_endpoint_collection.py에 상태 미수신/running/paused에서 Preview 허용, Execute 차단 회귀 추가. 13개 통과. Endpoint·Operate·Canvas 유휴 확인 후 실험 supervisor_api만 재시작. 실제 17080에서 BT down인 채 Preview가 목표 관절 개수 검증까지 통과 경로에 진입함을 확인(의도적으로 1개만 전달해 기존 UI 계획 보존). 실물 동작 없음.

2026-12-31T12:33:25+09:00



## 파일 변경 · runtime/leader.py

2026-12-31T12:23:05+09:00

내용 변경 관측 · SHA256 1c54b4a1379496dae9fcff2a036909a5bd7387508393948be4b4336b110f9ae0

[수집 파일](updates/files/1c54b4a1379496da/runtime/leader.py)

## 파일 변경 · ai_worker/ffw_joystick_controller/src/joystick_controller.cpp

2026-12-31T12:23:05+09:00

내용 변경 관측 · SHA256 ed059e551fc17f9152e71c6166a22fc371af70f0092a0349795360bbf569a5ed

[수집 파일](updates/files/ed059e551fc17f91/ai_worker/ffw_joystick_controller/src/joystick_controller.cpp)

## 파일 변경 · ai_worker/ffw_bringup/config/ffw_a3/ffw_a3_ai_hardware_controller.yaml

2026-12-31T12:23:05+09:00

내용 변경 관측 · SHA256 b1663656c8dd0d7533a643ba3fbfac0e8ce076ad4a7cbce9216f70c6d619456d

[수집 파일](updates/files/b1663656c8dd0d75/ai_worker/ffw_bringup/config/ffw_a3/ffw_a3_ai_hardware_controller.yaml)

## 변경 기록 · 2026-12-31 KST [A3 물병 RL] 실험 Worker 463b907 복제본. 리더암으로 자세를 잡을 때 실험 A3 오른쪽 스틱 X축이 리프트 높이를 변경하지 않도록 ai_worker/ffw_bringup/config/ffw_a3/ffw_a3_ai_hardware_controller.yaml에서 오른쪽 jog scale=0 지정. ai_worker/ffw_joystick_controller/src/joystick_controller.cpp에서 0인 경우 물리 lift 축만 중립으로 처리하여 UI 목표 전달·타임아웃·연속 녹화 토픽을 보존. runtime/leader.py에서 전용 빌드 runtime/a3_joystick/libjoystick_controller.so를 다음 인스턴스에만 읽기 전용 연결. README.txt 수정. ai_worker/ffw_joystick_controller/{CMakeLists.txt,test/teleop_transport_test.cpp}에 물리 축 양 끝과 UI 우선권 회귀 검증 추가. 실험 리더와 같은 이미지, 장치·네트워크 없는 컨테이너에서 빌드, CTest 6/6 통과. 12:15 기준 현재 리더 컨테이너는 실행 중이고 조이스틱은 inactive. 다음 현장 leader-stop/leader-start부터 적용되며 실기동·실물 이동은 수행하지 않음.

2026-12-31T12:23:05+09:00



## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js

2026-12-31T11:21:25+09:00

내용 변경 관측 · SHA256 b3b30c9e369396ee0f730ec1ffbce4ce1a7bcd47afe508367ac38c893a6b8393

[수집 파일](updates/files/b3b30c9e369396ee/cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js)

## 변경 기록 · 2026-12-31 11:20 KST [물병 RL] 실험 Cyclo feature-demo-prep 1807190 기반. cyclo_intelligence/docker/workspace/bt/trees/refilling_bottles_mlp.xml의 ArmStateGate_2 오른팔 7관절·그리퍼를 Inference Pose preparation의 Right arm → refilling bottles2로 추가.

2026-12-31T11:21:25+09:00

- cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js, src/utils/inferencePoseControl.test.js, src/components/InferencePosePanel.test.js(동일 UI 루트). 두 스위트 47건 통과, 기록 URDF 한계 및 최종 JS 목표값 8개 XML 대조. 기존 InferenceControlPanel 훅 경고 2개.
- 동일 UI 루트의 replica-build/{index.html,asset-manifest.json,static/js/main.213e2b77.js,static/js/main.213e2b77.js.LICENSE.txt} 및 실험 nginx에 정적 배포. 17080 HTTP 200·본문 일치 확인. 서비스 재시작·실물 이동 없이 검증.

## 파일 변경 · cyclo_intelligence/replica_table_dock/fixed_junctions.py

2026-12-30T10:34:57+09:00

내용 변경 관측 · SHA256 405fbef0efde03ed82e6763bf473e1eb744a98408123d67954e562eb32aaf3d4

[수집 파일](updates/files/405fbef0efde03ed/cyclo_intelligence/replica_table_dock/fixed_junctions.py)

## 변경 기록 · 2026-12-30 10:33 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907 복제본, 1222_mission rev88 bin_1. 09:57 d9e14525·10:03 69e80593의 도킹 관측 소실에 대해 cyclo_intelligence/replica_table_dock/fixed_junctions.py만 수정. table_back_corner의 짧은 사선에서 인접한 경계를 섞어 방향 검증 또는 네 번째 기준점 검증이 실패. recycling_bin 세 번째 교점의 두 번째 변에만 초기·재탐색 및 투영 추적 시 경사 극대점 직선 투표 적용. 19표본, ±7px 간격 0.25px, 기울기 13개 ±0.145, 잔차 0.95px, 서로 다른 표본 65% 이상, 대비 상한 120과 Huber 적합. 방향·재투영·독립 네 번째 기준점·시간·충돌 및 완료 판정 유지. 교시 및 미션 파일 변경 없음.

2026-12-30T10:34:57+09:00

실험 Cyclo 격리 이미지의 mission_rail_tracker에서 JPEG 순차 재생(위치 추정 성공 수, 실제 도킹 아님) d9e145 109→151/152, 69e80 131→181/181, 12/28 성공 47a11 138→185/186, 12/29 5459d 185→251/251, 883ec 68→99/99. 오늘 마지막 2.5초 독립 재탐색 0→20/20, 0→19/19. 연속 추정 통과 프레임 p95 약 55/53ms. 진단 PNG 별도 순차 0→26/26, 0→9/10(불완전 파일 제외), 12/28 31→32/32. 일부 교점 불일치는 계속 거부. 기준점 가림 2종·빈 영상·다른 대상 2종 거부. papercore·papertowel 교시 영상 추정값 전후 동일. basket LiDAR 목표 자체 비교 오차 0. 5개 waypoint의 global.xml·연결·local BT 확인. 격리 테스트 자료 및 임시 공간 보완 후 도킹·주행·중단과 재개·Canvas·Operate 등 147개 통과. 임시 컨테이너와 state/.bin-edge-1230 검증용 사본 정리. 실행 중인 실험 Cyclo에서 모듈 SHA256 405fbef0efde03ed82e6763bf473e1eb744a98408123d67954e562eb32aaf3d4 일치 확인. 다음 도킹 프로세스부터 적용. 운영·마운트·실험 서비스 재시작 및 실물 동작 없음. 실물 폐루프 정밀도·미션 완주는 미검증.

## 변경 기록 · 2026-12-30 10:17 KST [페이퍼타월] 진단만 · Cyclo 1807190 / Worker 463b907 복제본 1222_mission rev88, bin_1. 09:57 d9e14525 및 10:03 69e80593에서 Nav2 도착 후 VisionDock의 3초 유효 관측 소실. 마지막 유효 평면 오차 102.6/26.0 mm. 10:05 c82ec888은 Bin 제외. /mnt/ssd/robotis-replica-lab-archives/demo/<run>/{frames.jsonl,media.bin,phases.jsonl}, cyclo_intelligence/docker/workspace/logs/table_docking/20261230T010144*/report.json 대조. cyclo_intelligence/replica_table_dock/{fixed_junctions.py,rails.py}의 table_back_corner 짧은 변 이중 경계 선택이 방향·4번째 교점 검증 실패를 유발. 파일 변경 없이 메모리 내 3번 교점 사선만 국소 경사 피크들의 직선 지지로 선택(19표본, 기울기 13후보 ±0.145, 잔차 0.95px, 지지 65%), 나머지 판정 유지. 오프라인 전체 재탐색 및 rail_tracker 검증, 각 도킹 마지막 2.5초 JPEG 통과 0/20→20/20, 0/19→18/19, 12/28 47a11547 성공 대조 10/19→19/19. 첫 실패 PNG 015~025 별도 0/11→11/11. 변경 기록 외 수정·배포 없음. 실제 mission_rail_tracker 및 폐루프·오검출·기한 검증 전.

2026-12-30T10:19:27+09:00



## Run 실패 · 1222_mission bin_1 69e80593-5955-4721-8611-14412d4134a9

2026-12-30T10:03:57+09:00

bin_1: Waypoint task failed


[수집 파일](updates/files/265cc817c15bf5de/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/69e80593-5955-4721-8611-14412d4134a9.json)

## 도킹 진단 · 20261230T010144.439021Z_target_recycling_bin_087cba

2026-12-30T10:03:57+09:00

Docking feedback unavailable: taught: Cannot verify fourth fixture: stand_rear_right / approach: partition_top: Inconsistent fixture edge direction
taught: Cannot verify fourth fixture: stand_rear_right / approach: partition_top: Inconsistent fixture edge direction
taught: table_back_corner: Inconsistent fixture edge direction / approach: Cannot verify fourth fixture: stand_rear_right
taught: table_back_corner: Inconsistent fixture edge direction / approach: partition_top: intersection outside prediction
taught: table_back_corner: Inconsistent fixture edge direction / approach: partition_top: Inconsistent fixture edge direction
taught: Cannot verify fourth fixture: stand_rear_right / approach: partition_top: intersection outside prediction

[수집 파일](updates/files/0996bf1ba287ca6a/cyclo_intelligence/docker/workspace/logs/table_docking/20261230T010144.439021Z_target_recycling_bin_087cba/report.json)

## Run 상태 · 1222_mission · 69e80593-5955-4721-8611-14412d4134a9

2026-12-30T10:03:57+09:00

revision 88 · bin_1: Waypoint task failed

## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js

2026-12-29T20:45:18+09:00

내용 변경 관측 · SHA256 ba778ddadddb1e15804c21e769593aa9299d87f73e871a23154b4660b0667818

[수집 파일](updates/files/ba778ddadddb1e15/cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js)

## 변경 기록 · 2026-12-29 19:49 KST [페이퍼타월] 1022 실험 1222_mission rev88 타 네트워크 Codex 세션 인계. 공개 백업 994f7e8 (Cyclo 1807190 / Worker 463b907 복제) 기준 reports/SG2-1022_1222-mission-rev88_Codex-handoff.zip 생성. 실행순서와 5개 local BT, 도킹·통신·추론 결정, 과거 작업 48건, 도킹 설명 PDF, 3회 Run 비교 및 47a11547 실제 phases 상대시간, 코드 위치와 새 세션 프롬프트 포함. Git blob 대조·ZIP CRC·내용 SHA256 및 START_HERE 상대 링크 검증. 문서 배포용 로컬 파일이며 로봇·원격 저장소 변경 없음. ZIP SHA256 4ed5d0e5931c5f8cb3d30b2983daf621e851f19c5588d99da3530d52fc6b827d.

2026-12-29T19:53:38+09:00



## 변경 기록 · 2026-12-29 19:45 KST [페이퍼타월] YWhero/sg2-1222-mission-replica 공개 게시 완료. main 994f7e8d295b324854be46e2198448b9148f0e33. GitHub API 비로그인 조회로 공개 상태와 기본 브랜치 확인. README.md, 1222_mission/mission.json 및 room_yw_1208_crop.pgm의 Git 객체가 로컬 봉인 커밋과 일치.

2026-12-29T19:48:28+09:00



## 변경 기록 · 2026-12-29 19:33 KST [페이퍼타월] 공개 백업 994f7e8 게시 도우미 backups/transfer-20261229/github_account.py, publish.py. 기존 실험 Cyclo 1807190 / Worker 463b907. 계정 인증과 저장소 생성·푸시 오류 안내 분리, 자식 프로세스 종료 코드 전달. 두 파일 구문 검증. 재시도에서 YWhero 인증 성공, GitHub POST /user/repos HTTP 403 Resource not accessible by personal access token 확인. 원본 미션·커밋 변경 없음. 공개 업로드는 계정 측 권한 대기.

2026-12-29T19:38:07+09:00



## 변경 기록 · 2026-12-29 19:16 KST [페이퍼타월] 다른 SG2용 전체 실험 설정 백업. 원본 실험 Cyclo 1807190, Worker 463b907, 보조 소스 9d6fa54. 활성 저장 미션 1222_mission rev88, room_yw_1208_crop, Operate 연결 ID 37ef7755-c7fe-4c45-8dd2-bbb786484c9c.

2026-12-29T19:22:48+09:00

- backups/transfer-20261229/repository/에 단일 공개용 커밋 994f7e8d295b324854be46e2198448b9148f0e33 생성. lab/의 소스·UI·BT·지도·도킹 교시 기준, compose·Zenoh·RT·센서 오버레이, machine-reference/ 장비 대조값, models.lock.json·images.lock.json·rebuilt-runtime.lock.json, image-runtime/ 실행 레이어, restore.py·rebuild.py·aux_images.py 및 복원 안내 포함. 모델·데이터셋·런 원본·녹화·운영 로그·패키지 업로드 자격 증명·빌드 환경 덤프 제외. 원본 브랜치와 컨테이너 구동 상태 변경 없음.
- 파일/링크 6713개, 미션 5개 웨이포인트·bin travel BT, 원본 지도·LiDAR·통신 파일 바이트 대조. 공식 부모로 재구성한 이미지 4종을 장치·네트워크 없이 원래 이미지와 대조. 임시 새 워크스페이스의 카메라 매핑·Compose·로컬 마운트·덮어쓰기 방지 검증. 시험 이미지 정리. 다른 실기체 주행은 미검증.
- 개인 계정 YWhero 인증 확인. GitHub fine-grained PAT로 새 공개 저장소 생성을 시도했으나 HTTP 403(저장소 생성 권한). 업로드/공개 검증은 별도 기록한다.
- 새 Git checkout에서도 6713개 항목 무결성 검증 통과. backups/transfer-20261229/sg2-1222-mission-rev88.bundle (약 141 MiB) 오프라인 단일 파일을 생성하고 git bundle verify 성공.

## 변경 기록 · 2026-12-29 19:16 KST [페이퍼타월] 다른 SG2용 전체 실험 설정 백업. 원본 실험 Cyclo 1807190, Worker 463b907, 보조 소스 9d6fa54. 활성 저장 미션 1222_mission rev88, room_yw_1208_crop, Operate 연결 ID 37ef7755-c7fe-4c45-8dd2-bbb786484c9c.

2026-12-29T19:17:38+09:00

- backups/transfer-20261229/repository/에 단일 공개용 커밋 994f7e8d295b324854be46e2198448b9148f0e33 생성. lab/의 소스·UI·BT·지도·도킹 교시 기준, compose·Zenoh·RT·센서 오버레이, machine-reference/ 장비 대조값, models.lock.json·images.lock.json·rebuilt-runtime.lock.json, image-runtime/ 실행 레이어, restore.py·rebuild.py·aux_images.py 및 복원 안내 포함. 모델·데이터셋·런 원본·녹화·운영 로그·패키지 업로드 자격 증명·빌드 환경 덤프 제외. 원본 브랜치와 컨테이너 구동 상태 변경 없음.
- 파일/링크 6713개, 미션 5개 웨이포인트·bin travel BT, 원본 지도·LiDAR·통신 파일 바이트 대조. 공식 부모로 재구성한 이미지 4종을 장치·네트워크 없이 원래 이미지와 대조. 임시 새 워크스페이스의 카메라 매핑·Compose·로컬 마운트·덮어쓰기 방지 검증. 시험 이미지 정리. 다른 실기체 주행은 미검증.
- 개인 계정 YWhero 인증 확인. GitHub fine-grained PAT로 새 공개 저장소 생성을 시도했으나 HTTP 403(저장소 생성 권한). 업로드/공개 검증은 별도 기록한다.

## Run 실패 · 1222_mission-copy bin_1 5459d991-54e5-408c-870d-13a3e399bd30

2026-12-29T16:12:08+09:00

bin_1: Waypoint task failed


[수집 파일](updates/files/d66aabd125a58f68/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/5459d991-54e5-408c-870d-13a3e399bd30.json)

## Run 상태 · 1222_mission-copy · 5459d991-54e5-408c-870d-13a3e399bd30

2026-12-29T16:12:08+09:00

revision 89 · bin_1: Waypoint task failed

## Run 실패 · 1222_mission bin_1 883ecff4-55a8-49d7-8c43-b1b427dcf561

2026-12-29T14:18:28+09:00

bin_1: Waypoint task failed


[수집 파일](updates/files/ae448daac208816e/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/883ecff4-55a8-49d7-8c43-b1b427dcf561.json)

## 파일 변경 · runtime/bottle_jobs.py

2026-12-29T13:57:48+09:00

내용 변경 관측 · SHA256 d52966fdb02b5fac93caabd9a3efcee47b3e644a1ae9906c0d55a7529eb62dfa

[수집 파일](updates/files/d52966fdb02b5fac/runtime/bottle_jobs.py)

## 변경 기록 · 2026-12-29 13:44 KST [페이퍼타월] Cyclo 1807190 복제 기준, 1222_mission rev88 Run 47a11547-f0c2-4ca6-826c-984be2e5fe13. 보고 요청에 따라 reports/sg2-docking-20261229/SG2-Docking.pdf 및 reports/sg2-docking-20261229/SG2-Docking.docx 작성. 비전·LiDAR 기하, 제어·완료 조건, 기록 120건의 지점별 첫·마지막 오차를 코드와 대조. PDF 4쪽 및 Word 본문 확인. 단일 성공 사례이며 실물 반복정밀도 미측정. 코드·설정 변경, 배포 및 로봇 동작 없음.

2026-12-29T13:57:48+09:00



## 변경 기록 · 2026-12-29 10:13 KST [물병 RL] 실험 Cyclo feature-demo-prep 1807190 기반. 세 번째 병 데이터 수집 및 Stage 2 이어 학습 준비.

2026-12-29T13:57:48+09:00

- runtime/bottle_jobs.py에서 RL Canvas의 Prepare replay 작업에 선택한 실험 SSD 데이터셋의 rlt/만 쓰기 마운트로 추가했다. 원본 에피소드와 그 외 데이터셋은 replay 작업에서 읽기 전용이다. README.txt에 UI 녹화·변환·부모 replay 선택 순서·별도 체크포인트 이름을 기록했다.
- ./lab check 통과. 원래 replay 4개가 5453 transitions, 실행 주체 미상 0으로 검증됨. 일회용 데이터에서 원본 GR00T 특징을 GPU로 1프레임 다시 추출하고 캐시 845프레임과 함께 replay 생성을 완료했다. 선택한 rlt/ 쓰기와 원본 메타데이터 쓰기 거절도 확인했다.
- 기존 두 번째 병 데이터를 다섯 번째 데이터셋으로 사용한 오프라인 시험에서 6950 transitions, 실행 주체 미상 0. 실제 CUDA Resume 1 step 완료(critic 20000→20001, actor 15000). 시험 데이터·출력·컨테이너 정리. 세 번째 병 녹화·실물 동작·정책 배포는 수행하지 않았다. 현장 수동 시범에 필요한 A3 리더와 풋스위치는 점검 시 호스트에서 미검출.

## 변경 기록 · 2026-12-28 16:28 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 사용자 지정 공개 저장소 HYHero/1222-mission-20261224-181020, 커밋 5a358681162a5bd0904bd7fc043e03d24746edeb.

2026-12-28T16:29:13+09:00

- 1222_mission rev88 Operate 47a11547-f0c2-4ca6-826c-984be2e5fe13, 421.449초, 관찰점 복귀 성공. 후속 70ccfe48-3fd2-4e6d-97a5-c156d663ab0c, 12.712초, 다음 관찰 로딩 중 취소. 두 회차를 runs/2026-12-28/16-09-50_KST_47a11547/ 및 runs/2026-12-28/16-16-52_KST_70ccfe48/ 로 공개. README.md와 runs.csv 수정. Hub 자동 .gitattributes는 위 두 navigation/navigation_0.mcap LFS 행만 추가.
- 로컬 state/1222-mission-20261228-160950-47a11547/ (25개), state/1222-mission-20261228-161652-70ccfe48/ (22개) 각 README.md, SHA256SUMS, camera_index.csv, videos/{head,left,right,demo}.mp4, raw/{frames.jsonl,media.bin,capture.json}, replay/{header.json,plan.json,phases.jsonl,samples.jsonl,result.json}, map/room_yw_1208_crop.{pgm,yaml}, navigation/{navigation.json,navigation_events.jsonl,navigation_0.mcap,metadata.yaml}, operate/activity.jsonl. 성공분만 replay/{nodes,inference}.jsonl, operate/last_attention.json(파일 시각 기준). state/hyhero-run-index/{README.md,runs.csv} 갱신. 원본은 기존 SSD 데모 파일에 로컬 링크, 공개본은 실제 바이트. 노트북 화면 녹화 제외. 실험 소스·실행 상태 변경 없음.
- 두 회차 원본 JPEG 총 9300장. MCAP 메시지 108467/3296건과 수집 통계 일치. 업로드 응답 시간 초과 후 이미 반영된 원격 커밋 확인. 신규 및 갱신 파일 49개 2476353345 bytes 해시와 크기 일치. 비로그인 영상·원본·MCAP·색인 14개 범위 요청 HTTP 206 확인. 기존 자료 22개 유지. 임시 스크립트와 임시 컨테이너 정리.

## 변경 기록 · 2026-12-28 16:06 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission Operate 2217d3bd-d32e-4165-95c2-f93de1514e4a, bin_1 및 1222_observation.

2026-12-28T16:08:43+09:00

- bin_1 도착 및 Docking Pose 후 Vision Docking이 60초 만료. 진단 마지막 구간 full 23회 성공, projected_corners 23회 table_back_corner 방향 불일치로 연속 확인 불가. cyclo_intelligence/replica_table_dock/rails.py 에서 recycling_bin 투영 기준점 검출 실패 시 동일 영상·동일 시한에 120ms 이상 남았을 때만 전체 탐색 1회. 복구 시 quality.fixture_reacquired 표시. 네 번째 교차점, ViSP, 연속 프레임, TF, LiDAR, XY 10mm, yaw 1도와 영상 500ms 기준 유지.
- cyclo_intelligence/docker/workspace/logs/table_docking/20261228T064739.934309Z_target_recycling_bin_935d52/ 원본 32장으로 장치·네트워크 없는 실험 Cyclo 이미지에서 순차 재생. 영상별 처리 기한 320ms, 31장 통과(전체 2, 재탐색 29), 연속 최대 17장. 1장은 4번째 기준점 확인 실패 등으로 거부. 성공 처리시간 중앙값 73.8ms, p95 112.9ms. 짧은 잔여시간·초기 전체 탐색·Basket 재시도 제외 확인. 실험 BT 정지 상태, 다음 실행에서 소스 로드. 실물 도킹은 미실시.
- Qwen 원문 4회 동일, 첫 장은 별도 검사 거부, 뒤 3회 승인. 클라이언트가 승인 상태를 구별하지 않고 실행 전환 시 말풍선 제거. 실제 노트북 당시 화면은 미확인. cyclo_intelligence/orchestrator/ui/src/features/autonomyCanvas/components/ 아래 CoreConfirmation.js(추가), OperateRobotThought.js, workspace/AutonomySceneSurface.js, OperateExperience.css. 고정 관찰 미션에서 기존 서버 이벤트로 대기·승인 횟수 표시, Mission accepted부터 실제 mission_dispatched 후 3초까지 별도 확인 표시. 기존 Qwen 종료 및 미션 시점 유지.
- UI 테스트 33건 통과. cyclo_intelligence/orchestrator/ui/replica-build/ 아래 index.html, asset-manifest.json, static/js/main.790b74ff.js 및 LICENSE.txt, static/js/948.eb6cf9fe.chunk.js, static/css/948.953508ac.chunk.css 빌드. 실험 nginx에 정적 파일만 반영, 17080 응답과 HTML·JS·CSS 일치. 임시 빌드·테스트 및 컨테이너 정리. 실제 미션 실행·SG2 재시작 없음.

## 파일 변경 · cyclo_intelligence/replica_table_dock/rails.py

2026-12-28T16:03:33+09:00

내용 변경 관측 · SHA256 08785e2c8d6cc9c9d7de0bb3580a8924bcfb80f84c379b9f794d683cf5080807

[수집 파일](updates/files/08785e2c8d6cc9c9/cyclo_intelligence/replica_table_dock/rails.py)

## 도킹 진단 · 20261228T064739.934309Z_target_recycling_bin_935d52

2026-12-28T15:48:23+09:00

Docking timed out: table_back_corner: Inconsistent fixture edge direction
table_back_corner: Inconsistent fixture edge direction

[수집 파일](updates/files/60635df8d7b2b6c4/cyclo_intelligence/docker/workspace/logs/table_docking/20261228T064739.934309Z_target_recycling_bin_935d52/report.json)

## 변경 기록 · 2026-12-28 15:33 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. Operate 기동 전 지도 일치 검사 및 Worker memlock

2026-12-28T15:38:03+09:00

- 12/28 14:52:46, 14:53:05 KST, room_yw_1208_crop Operate 시작 409 (Run 생성 전). Map Server와 달리 전역 비용지도 100×100, 원점 0,0. 당시 planner static_layer 미수신 및 Zenoh SHM OS error 12. 이전 한도가 유력한 요인이지만 실패 당시 잠금 사용량은 미측정.
- compose.host.json, runtime/transport.py. 실험 Worker만 프로세스별 memlock soft/hard 256→512 MiB. 기존 로그 backups/worker-nav-20261228T062316Z.tar.gz 보관 후 같은 이미지로 Worker만 재생성. 실험 UI 제어 서비스 및 Cyclo 내 supervisor_api 갱신. SG2, 라우터, Cyclo 및 데모 컨테이너 ID 유지.
- cyclo_intelligence/docker/supervisor_api/mission_navigation.py, navigation.py, app.py. 세션별 startup_check를 경로 검사와 구분하고 활성 map_server, YAML·발행자·GetMap, 새 비용지도 형상과 TF 경계 검사 후에만 Run 및 Operate 허용. 위치 지정 후 읽기 전용 재확인. 최초 시험에서 초기 자세 지정 전 AMCL 방향 분산 -3.24e-14를 관측해 지도 준비와 위치 신뢰도 검사를 분리. 실제 출발 시 AMCL·LiDAR·경로 검사 및 기존 정지 조건 유지.
- cyclo_intelligence/orchestrator/ui/src/features/ 아래 mapWorkspace/MapWorkspace.js, mapWorkspace/lib/workspaceRuntime.js, mapWorkspace/hooks/useWorkspaceNavigationSession.js, mapWorkspace/presentation/buildWorkspaceChrome.js, mapWorkspace/presentation/buildWorkspaceHud.js, mapWorkspace/components/workspace/StageHeader.js, missionCanvas/components/stages/RunStage.js, missionCanvas/components/run/RunSessionPanel.js, autonomyCanvas/components/workspace/OperateStageHud.js. 확인 중 1.5초 간격 상태 조회, 지도 상태와 사유 표시. Localize·Stop 유지. cyclo_intelligence/orchestrator/ui/replica-build/ 의 index.html, asset-manifest.json, static/js/main.416f2b3a.js, static/js/897.eb16aa6d.chunk.js 등 정적 산출물 배포. 17080 실응답 HTML과 두 JS 바이트 일치.
- 검증. host/private 구성 통과, UI 28건 통과, 세션 초기화와 서버 승인 분기 검사. 실험 Nav2 무주행 기동 3회 모두 134×152, 0.05m, (-5.46,-2.428) 수신. 최종판 14.32초 및 13.53초 준비 완료, 읽기 전용 재검사 ROUTE_OK. 세 번째 기동 planner_server VmLck 453892 KiB, smoother_server 504324 KiB. 시험 중 지도 미수신과 SHM OS error 12 재발 없음. 시험 Nav2 종료, 임시 빌드와 테스트 제거. 실제 초기 위치 전송, 미션 실행, 실주행 미실시.

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/mission_navigation.py

2026-12-28T15:32:52+09:00

내용 변경 관측 · SHA256 ecd5478e51e0c2d3e6b40306d0d6d93b34980075508d49969129a73dc400011b

[수집 파일](updates/files/ecd5478e51e0c2d3/cyclo_intelligence/docker/supervisor_api/mission_navigation.py)

## 파일 변경 · runtime/transport.py

2026-12-28T15:27:43+09:00

내용 변경 관측 · SHA256 99e4992acc27559855c8a3543a3b224ddf2e811d1a5ceb0a3ad39e5d3f3ea316

[수집 파일](updates/files/99e4992acc275598/runtime/transport.py)

## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/features/missionCanvas/components/run/RunSessionPanel.js

2026-12-28T15:27:43+09:00

내용 변경 관측 · SHA256 662ce469dd373a88b8f668c6f8a55ce9fad14dfc2d7e72c7921fd633d9a79edd

[수집 파일](updates/files/662ce469dd373a88/cyclo_intelligence/orchestrator/ui/src/features/missionCanvas/components/run/RunSessionPanel.js)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/mission_navigation.py

2026-12-28T15:27:43+09:00

내용 변경 관측 · SHA256 bbd3c1b4023f3dea8a0881aef7a33a2ae62fa9e7bc3c5b63f47503440ba7a9f8

[수집 파일](updates/files/bbd3c1b4023f3dea/cyclo_intelligence/docker/supervisor_api/mission_navigation.py)

## 파일 변경 · compose.host.json

2026-12-28T15:27:43+09:00

내용 변경 관측 · SHA256 9a3e25eeee2a909d6046626f2ac3bb40f1fec0eccc65e42dccf5bbf6980d6e07

[수집 파일](updates/files/9a3e25eeee2a909d/compose.host.json)

## 파일 변경 · runtime/bottle_jobs.py

2026-12-28T14:46:53+09:00

내용 변경 관측 · SHA256 12d407c12391f848743f53f199ec87c7fd64be359c0b6ce49dc1eae25af38f34

[수집 파일](updates/files/12d407c12391f848/runtime/bottle_jobs.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/rl_playground.py

2026-12-28T14:46:53+09:00

내용 변경 관측 · SHA256 575027928dc41732c70be9ff356bf216fa64467db771aeb5f0494e83ecdb3b46

[수집 파일](updates/files/575027928dc41732/cyclo_intelligence/docker/supervisor_api/rl_playground.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/replica_bottle_job.py

2026-12-28T14:46:53+09:00

내용 변경 관측 · SHA256 b9d236a98e2b9ec80e5672dec170e3c7df160422c342ee8bf4cb15e33c58650a

[수집 파일](updates/files/b9d236a98e2b9ec8/cyclo_intelligence/docker/supervisor_api/replica_bottle_job.py)

## 변경 기록 · 2026-12-28 14:31 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev84 → 88. 이전 편집기에서는 두 도킹 블록으로 보였지만 저장 XML에는 지점별 태그가 남아 있었다. 요청에 따라 실제 BT 노드와 저장 형식을 VisionDock(target=papercore, recycling_bin, papertowel) 및 LidarDock(target=basket)으로 교체. 기존 태그도 읽을 수 있도록 유지하고 잘못된 센서와 대상 조합을 거부한다. 각 지점 timeout 60.0초, 기존 실행기 인자와 교시값 유지. Basket은 LiDAR 실행기로 명시 고정.

2026-12-28T14:46:53+09:00

구현 경로 cyclo_intelligence/shared/shared/docking_targets.py, cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py, cyclo_intelligence/docker/supervisor_api/{autonomy_runtime_control.py,canvas_plan.py,canvas_preload.py}, cyclo_intelligence/orchestrator/ui/src/{constants/dockingBlocks.js,utils/btXmlSerializer.js,features/missionCanvas/components/run/localBtParameters.js}. 실험 UI 빌드 cyclo_intelligence/orchestrator/ui/replica-build/{index.html,asset-manifest.json,static/js/main.d51c0bda.js,static/js/main.d51c0bda.js.LICENSE.txt,static/js/897.e8a4629b.chunk.js}. robotis_1022_replica-cyclo의 /usr/share/nginx/html에 UI 배포, 유휴 상태에서 실험 supervisor_api만 재시작.
저장 경로 cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/{1222_mission/locals/{waypoint_1_2,waypoint_2,waypoint_3_2,waypoint_4}/main.xml,1222_mission/mission.json,.revisions/1222_mission.revision}. 실험 API로 각 리비전을 확인해 저장하고 API 응답과 디스크 대조. 도킹 태그·target 및 저장 리비전 외 동일. cyclo_intelligence/replica_table_dock/targets 아래 66개 파일 해시 동일. 격리 검증에서 기존 및 신규 TreeLoader 설정, 모의 실행기 호출 인자, 31개 지점 조합 × 첫 모델 모드 2종의 실행 계획 일치. 백엔드 158건, UI 65건 통과. 17080 HTML과 정적 파일 18개 대조, 실험 Cyclo healthy 및 API rev88 확인. 실물 Run·이동·노트북 브라우저 검증은 수행하지 않음. 운영 환경 변경 없음.

[2026-12-28 14:42 KST] 실험 Cyclo 물병 RLT 및 RL Canvas 복구
기준: 운영 cyclo_intelligence_feature_demo 작업 트리(HEAD 1807190) 및 실제 운영 컨테이너 마운트. 실험 GR00T 이미지는 원본 1.3.5-arm64 53개 레이어에 실험 스냅샷 1개를 추가한 기존 버전.
- compose.private.json, runtime/groot_best.py, runtime/update_replica.py, cyclo_intelligence/docker/huggingface/hub/models--nvidia--Cosmos-Reason2-2B/ (읽기 전용 하위 마운트용 빈 디렉터리). 원본 모델 /mnt/ssd/cyclo_intelligence/docker/workspace/model/groot 아래 RobotisSW/refilling_dispenser_tr_60k, RobotisSW/refilling_dispenser_tuned_60k, RobotisSW/refilling_dispenser_sep_ins_60k, refilling_bottles_30k, refilling_bottles_tuned_30k만 Cyclo/GR00T에 읽기 전용 연결. GR00T 학습용 /huggingface_hub에도 동일 Cosmos 스냅샷 연결.
- /mnt/ssd/robotis-main-lab-models/bottle-rl 아래 checkpoint, dataset/autonomy_capture, dataset/risk_annotations, dataset/risk_guard, lerobot, rosbag2. 원본 체크포인트/annotation은 feature_demo의 실제 /workspace, 데이터는 원본의 별도 SSD 마운트에서 복사. 개인 사본 약 40 GiB. 기존 실험의 비어 있던 rosbag2/lerobot 및 autonomy_capture 디렉터리에만 대체 마운트. 운영 경로 쓰기 없음.
- cyclo_intelligence/docker/workspace/bt/trees/refilling_bottles_mlp_2.xml, refilling_bottles_mlp_sep.xml, refilling_bottles_sep.xml 추가. 물병 트리 10개가 원본과 바이트 일치.
- runtime/control.py, runtime/bottle_jobs.py, cyclo_intelligence/docker/supervisor_api/replica_bottle_job.py, cyclo_intelligence/docker/supervisor_api/rl_playground.py. 원본 Stage 1/2, replay, validate, risk 및 LeRobot 데이터 편집/변환을 전용 Unix 소켓에 연결. 고정 CLI, 실험 이미지 ID, 데이터별 쓰기 범위, 1000:1000, 외부 네트워크 없는 일회성 프로세스. 원본 CLI의 진행 출력·종료 코드와 중단 경로 전달. 이미지 내 실제 편집 인터프리터 /opt/venv/bin/python 사용.
- README.txt 사용 순서 기록. 실험 Cyclo 및 UI 제어 서비스에 반영, 실험 groot/lerobot 컨테이너는 시작하지 않고 마운트만 재생성. SG2 컨테이너 ID 유지.
- 검증: 실제 Cyclo Stage 1/2 ready/completed, replay ready, datasets 14, latest resolve 및 설치된 prepare_bundle 성공. encoder/actor/training state/replay SHA256 일치, 기본 GR00T provenance 457e89a52114…, TT-RTC ready. 격리된 기존 GPU 이미지에서 CUDA 스칼라 연산 및 학습 CLI 진입점 확인. CPU에서 저장된 한 샘플로 원본 actor 출력 (1,10,16) 유한값. LeRobot 편집·변환 모듈 import 확인. 검증용 컨테이너 자동 삭제. 실물 동작·새 훈련 미실행.
- 제한: 원본 sep_ins_60k (2ad85f44552d…)와 일치하는 actor manifest는 검사한 Stage 2 번들 53개 중 0개. 일치 검사를 우회하지 않음. 최신 표준 actor qualification은 training_only_not_deployment_validated.

## 파일 변경 · runtime/update_replica.py

2026-12-28T14:36:39+09:00

내용 변경 관측 · SHA256 cf4df87aeda1d1f116dd72fb2686f761eeb0628872808be1c31314eb877bfad4

[수집 파일](updates/files/cf4df87aeda1d1f1/runtime/update_replica.py)

## 파일 변경 · runtime/groot_best.py

2026-12-28T14:36:39+09:00

내용 변경 관측 · SHA256 a313b7afc527f259c8a8e2c36701a94553b1088b465e24b83eb34e8ee19dcfec

[수집 파일](updates/files/a313b7afc527f259/runtime/groot_best.py)

## 파일 변경 · runtime/control.py

2026-12-28T14:36:39+09:00

내용 변경 관측 · SHA256 0cebfa6e76b8f459e7286efc286a603460c2cb070761ed08589bf11ce650956b

[수집 파일](updates/files/0cebfa6e76b8f459/runtime/control.py)

## 파일 변경 · cyclo_intelligence/shared/shared/docking_targets.py

2026-12-28T14:36:39+09:00

내용 변경 관측 · SHA256 0c8b03b9aa266c1095802f3fc1b7065060b19291959cb30f5cb5d0bedb51c554

[수집 파일](updates/files/0c8b03b9aa266c10/cyclo_intelligence/shared/shared/docking_targets.py)

## 변경 기록 · 2026-12-28 14:31 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev84 → 88. 이전 편집기에서는 두 도킹 블록으로 보였지만 저장 XML에는 지점별 태그가 남아 있었다. 요청에 따라 실제 BT 노드와 저장 형식을 VisionDock(target=papercore, recycling_bin, papertowel) 및 LidarDock(target=basket)으로 교체. 기존 태그도 읽을 수 있도록 유지하고 잘못된 센서와 대상 조합을 거부한다. 각 지점 timeout 60.0초, 기존 실행기 인자와 교시값 유지. Basket은 LiDAR 실행기로 명시 고정.

2026-12-28T14:36:39+09:00

구현 경로 cyclo_intelligence/shared/shared/docking_targets.py, cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py, cyclo_intelligence/docker/supervisor_api/{autonomy_runtime_control.py,canvas_plan.py,canvas_preload.py}, cyclo_intelligence/orchestrator/ui/src/{constants/dockingBlocks.js,utils/btXmlSerializer.js,features/missionCanvas/components/run/localBtParameters.js}. 실험 UI 빌드 cyclo_intelligence/orchestrator/ui/replica-build/{index.html,asset-manifest.json,static/js/main.d51c0bda.js,static/js/main.d51c0bda.js.LICENSE.txt,static/js/897.e8a4629b.chunk.js}. robotis_1022_replica-cyclo의 /usr/share/nginx/html에 UI 배포, 유휴 상태에서 실험 supervisor_api만 재시작.
저장 경로 cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/{1222_mission/locals/{waypoint_1_2,waypoint_2,waypoint_3_2,waypoint_4}/main.xml,1222_mission/mission.json,.revisions/1222_mission.revision}. 실험 API로 각 리비전을 확인해 저장하고 API 응답과 디스크 대조. 도킹 태그·target 및 저장 리비전 외 동일. cyclo_intelligence/replica_table_dock/targets 아래 66개 파일 해시 동일. 격리 검증에서 기존 및 신규 TreeLoader 설정, 모의 실행기 호출 인자, 31개 지점 조합 × 첫 모델 모드 2종의 실행 계획 일치. 백엔드 158건, UI 65건 통과. 17080 HTML과 정적 파일 18개 대조, 실험 Cyclo healthy 및 API rev88 확인. 실물 Run·이동·노트북 브라우저 검증은 수행하지 않음. 운영 환경 변경 없음.

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 1b15a58c539e7a2b77da410fcef0541ff390f03c9b1442e51d96190c5375a8d2

[수집 파일](updates/files/1b15a58c539e7a2b/cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 6c5eb7cac5dad4c51b58b46d6ca91b464eafbe3a344100fb53e3db6f9938f9ab

[수집 파일](updates/files/6c5eb7cac5dad4c5/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 648002e46503db418cfe47928fe0f4902dfcd3be3186c6ef22c9cf881989729d

[수집 파일](updates/files/648002e46503db41/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 a1d63a7d65c2c870d6dda89f2e9ed3a176db1d7e94a32bf3979cbfa935ddad11

[수집 파일](updates/files/a1d63a7d65c2c870/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 0dfc0d9d795da93c90e0c020cd607feeac5f6ee4365292ce7280b2beba5203ef

[수집 파일](updates/files/0dfc0d9d795da93c/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 3ed866c681713f06d43108ffb9f41b8f2cfd0a34a9931f5bb825ba0c3473b740

[수집 파일](updates/files/3ed866c681713f06/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_preload.py

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 49f263e328b5381a4d68eb648aebe9172110ca51744ce7e43d82f85df4327353

[수집 파일](updates/files/49f263e328b5381a/cyclo_intelligence/docker/supervisor_api/canvas_preload.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_plan.py

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 f573d98107695d61936a40f13bc361d8f64079e6fecef672d386c0473a2e8475

[수집 파일](updates/files/f573d98107695d61/cyclo_intelligence/docker/supervisor_api/canvas_plan.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/autonomy_runtime_control.py

2026-12-28T14:31:30+09:00

내용 변경 관측 · SHA256 2b39e542795866aea3b03fee353462e38ea7d2fc15d311c77f283ca5514cfbeb

[수집 파일](updates/files/2b39e542795866ae/cyclo_intelligence/docker/supervisor_api/autonomy_runtime_control.py)

## 변경 기록 · 2026-12-28 14:23 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev84를 포함한 편집기에서 위치별 도킹 4종을 따로 찾아야 하는 문제. 이미 공통 TableDock 실행기와 교시 데이터가 있으므로 편집용 Vision Docking(papercore/papertowel/recycling_bin), LiDAR Docking(basket)으로 통합했다. ROS 수신 및 기본 팔레트, 카드 대상 표시, 파라미터 선택, 기존 XML과 Action ID 및 TableDock 별칭 읽기, 저장 시 기존 실행 태그로 변환, Run의 파라미터 편집과 센서별 대상 검사 적용. 새 블록 기본 target은 각각 papercore, basket, timeout 60초. 실험 기본 basket=lidar 기준. 팔레트 통합으로 새로운 위치의 센서 교시를 대체하지 않는다.

2026-12-28T14:26:23+09:00

경로 cyclo_intelligence/orchestrator/ui/src/{constants/dockingBlocks.js,constants/btNodeCatalogFallback.js,features/btEditor/btCatalogSlice.js,features/btEditor/parameters/BtParameterPanel.js,features/btEditor/parameters/parameterPolicy.js,components/bt/BTNodePalette.js,components/bt/BTActionNode.js,utils/btTreeParser.js,utils/btXmlSerializer.js,features/missionCanvas/components/run/localBtParameters.js}. 배포 cyclo_intelligence/orchestrator/ui/replica-build/{index.html,asset-manifest.json,static/js/main.297222d8.js,static/js/main.297222d8.js.LICENSE.txt,static/js/897.8d7b2dc2.chunk.js}, 기존 static/js/979.8de203d2.chunk.js 재사용. 실험 robotis_1022_replica-cyclo /usr/share/nginx/html 아래 신규 정적 자원과 index.html만 배포. 17080 응답 HTML 및 18개 정적 자원 바이트 일치.
격리 임시 빌드와 모의 UI·미션 복사본 검사 8개 스위트 66건 통과. 실제 미션 파일과 복사본 전부 동일 확인. 미션·기존 블록 이름·도킹 교시·제어기·운영 환경 변경 및 서비스 재시작 없음. 물리 주행 및 노트북 브라우저에서의 직접 조작 미검증.

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-28T14:16:18+09:00

내용 변경 관측 · SHA256 3b02c3f99eefc138658e67a018bb9b39bcad2606e5ed2bf685870241f92ebff2

[수집 파일](updates/files/3b02c3f99eefc138/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_5/main.xml

2026-12-28T14:16:18+09:00

내용 변경 관측 · SHA256 1be237f8edab850cb71e1c2190fffda1d613df7601fb174c18ca9aa6b47c95db

[수집 파일](updates/files/1be237f8edab850c/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_5/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml

2026-12-28T14:16:18+09:00

내용 변경 관측 · SHA256 d3b81aa11b88f19f9af62084b651a5b03aee9713e83817842c303439a0bbd515

[수집 파일](updates/files/d3b81aa11b88f19f/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml

2026-12-28T14:16:18+09:00

내용 변경 관측 · SHA256 b95c9799c1b755168d08c18d780f46efa55ff15133985068cf29f06f5d209edf

[수집 파일](updates/files/b95c9799c1b75516/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml

2026-12-28T14:16:18+09:00

내용 변경 관측 · SHA256 a4b55d787ecc9c8c53f2552a49848b2311566a6acc65ad9ba7675ace8225dd3d

[수집 파일](updates/files/a4b55d787ecc9c8c/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml

2026-12-28T14:16:18+09:00

내용 변경 관측 · SHA256 315cef4fb048f06b5cb2ca614f84271bc2bcbb0690dbebfecac36b60df4e03c3

[수집 파일](updates/files/315cef4fb048f06b/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml)

## 변경 기록 · 2026-12-28 14:16 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev79 → 84. Mission Design과 데모에서 역할을 읽기 쉽도록 사용자 승인안에 따라 5개 Waypoint의 실행 블록 37개와 Sequence 9개의 XML name만 교체. 상위 이름은 Remove Core, Dispose Core, Pick Roll, Approach Holder, Install Roll. cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/{waypoint_1_2,waypoint_3_2,waypoint_4,waypoint_5,waypoint_2}/main.xml. 실험 Canvas 및 Operate 유휴 상태에서 BT API로 순서대로 저장. 동일 미션 mission.json의 revision과 room_yw_1208_crop/.revisions/1222_mission.revision은 자동 갱신. 다섯 XML의 validate_tree 통과, API 재조회와 원본 대비 파일 대조로 name 외 블록 종류·순서·파라미터·모델·25cm 후진, global.xml·travel.xml·Waypoint와 메타데이터 불변 확인. 저장본 반영 완료. 실물 실행, 운영 환경 변경, 컨테이너 재시작 없음. 브라우저 표시 미확인.

2026-12-28T14:16:18+09:00



## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-28T11:31:03+09:00

내용 변경 관측 · SHA256 9245146e2b3285ea1c85aac8539f269bd8cf53dce81bd15864ee00cb824efd7f

[수집 파일](updates/files/9245146e2b3285ea/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml

2026-12-28T11:31:03+09:00

내용 변경 관측 · SHA256 2d82c7c00b2b74d7c62b6a3ccab2e3e5d94f00881f35d508f514934944a7c526

[수집 파일](updates/files/2d82c7c00b2b74d7/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml)

## 변경 기록 · 2026-12-28 11:30 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev78 → 79. Operate 790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7의 papertowel_1 도킹 후 1222_observation 복귀에서 출발 지점이 비용지도상 차단되어 NavFn 208이 7회 발생. 앞선 격리 정적 지도 시험에서 도킹 좌표의 오류 재현, 후진 0.25m 모의 좌표에서 경로 생성과 재검사 통과. 당시 동적 비용지도 미보존. 실험 Canvas·Operate 유휴 상태에서 로컬 미션 API로 cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml의 Papertowel_Clear 직후 같은 Sequence 마지막에 BaseMove Papertowel_Retreat 1개 추가(backward, 0.25m, 0.05m/s, timeout 15s). 같은 미션의 mission.json과 상위 .revisions 버전은 저장 API로 자동 갱신. API 재조회·디스크 대조로 XML과 revision 외 미션 데이터 동일 확인. Nav2 및 안전 조건 변경 없음. 다음 저장본 실행부터 적용, 실물 이동·재시작·운영 변경 없음.

2026-12-28T11:31:03+09:00



## 파일 변경 · runtime/demo_capture/render.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 542f3f44864201cb7d4c74c42b822e32df7b732e83153bd3df27da8b28aa740b

[수집 파일](updates/files/542f3f44864201cb/runtime/demo_capture/render.py)

## 파일 변경 · runtime/demo_capture/navigation_capture.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 5f45bfec14f45bcdb8460775e966950cc2022ff8af26a29cda627f945b1404f4

[수집 파일](updates/files/5f45bfec14f45bcd/runtime/demo_capture/navigation_capture.py)

## 파일 변경 · runtime/demo_capture/capture.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 fa8e2f2d66e2005d19065926535546181d735837bc6ea30cbdd6c9963307d5e7

[수집 파일](updates/files/fa8e2f2d66e2005d/runtime/demo_capture/capture.py)

## 파일 변경 · runtime/demo.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 c27de92a947493be3e748cce22bd1f18091cdef3186388356d674bb860941364

[수집 파일](updates/files/c27de92a947493be/runtime/demo.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/inference/supervisor.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 bc7e5447c2d9957846ecae319c149ef1c12638777c7466fd4ef240fb7a7cae50

[수집 파일](updates/files/bc7e5447c2d99578/cyclo_intelligence/orchestrator/orchestrator/bt/inference/supervisor.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/bt_node.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 3431980cd15b22e724ab2450ac62ead03c7aca9332fa99c315495c2e49f36d65

[수집 파일](updates/files/3431980cd15b22e7/cyclo_intelligence/orchestrator/orchestrator/bt/bt_node.py)

## 파일 변경 · ai_worker/ffw_navigation/launch/navigation.launch.py

2026-12-28T10:39:23+09:00

내용 변경 관측 · SHA256 83bc8e5f5d35559083696d81c9734355c17656b8f8498934581d8d5b37700793

[수집 파일](updates/files/83bc8e5f5d355590/ai_worker/ffw_navigation/launch/navigation.launch.py)

## 변경 기록 · 2026-12-28 10:38 KST [페이퍼타월] 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev78 Operate 790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7. 진단 rosbag 한도 도달 시 데모에 Nav2 계산 근거가 빠졌고 일반 /task/inference_status 1564건 모두 0이라 BT가 직접 제어한 추론도 Ready로 표시됐다.

2026-12-28T10:39:23+09:00

runtime/demo.py, runtime/demo_capture/capture.py, runtime/demo_capture/navigation_capture.py(신규), ai_worker/ffw_navigation/launch/navigation.launch.py, README.txt. 기존 데모 ON·실험 ROS 88에서만 ai_worker/docker/workspace/.replica-demo-paths 플래그를 녹화기 시작 때 생성하고 종료 때 해제. 다음 Nav2 런치에만 FollowPath.visualize=true, TrajectoryVisualizer.trajectory_step=1500 적용. /trajectories 구독 없이 MPPI 선택 경로만 수집. 지도 및 상태 해석기 읽기 전용. Run 중 별도 nice 18 프로세스가 raw CDR BEST_EFFORT, 96개·16 MiB 제한 큐와 쓰기 스레드로 지도, TF, 전역 경로, 선택 궤적 10 Hz, 변환 경로 5 Hz, 비용지도 2 Hz, 좌우 5 Hz·병합 15 Hz LiDAR, cmd_vel 계열 25 Hz, odom 20 Hz, BT·액션 상태 기록. 같은 BT 메시지에서 관측한 재계산 근거 외에는 unknown. SSD demo/<run_id>/{navigation/,map/,navigation_events.jsonl,navigation.json}, Run 6 GiB 중 최대 384 MiB, 총 30 GiB·SSD 20 GiB 여유 유지. 큐 포화 시 샘플을 버리고 한도 도달 시 주행 녹화 종료. 기존 진단과 독립, 자동 전송 없음.
cyclo_intelligence/orchestrator/orchestrator/bt/{bt_node.py,canvas_trace.py,inference/supervisor.py}, cyclo_intelligence/docker/supervisor_api/{canvas_replay.py,replica_inference.py(신규)}, runtime/demo_capture/render.py. BT 기존 비동기 큐로 inference.jsonl에 요청/확인/실패·동기화 만료 시점 기록. Replay·MP4 동일 해석. 기존 자료는 실제 XML+노드 이벤트로만 보완, 과거 파일 변경 없음. 직접 제어 명령 응답은 매 프레임 처리 결과가 아님.
검증 완료. 네트워크 및 실물 장치 분리 일회용 컨테이너에서 181개 통과, 모의 MP4 5개 상태, Fast DDS 651건 및 Zenoh 650건 MCAP 재독출, 포화 드롭·근거 분류, 지도 복사, Worker 활성/비활성/다른 도메인 런치 YAML 비교. 실험 소스 경로 확인. 기존 자동 녹화 ON, 실험 컨테이너 정지 상태 유지. 다음 ./lab start 및 새 Navigation부터 적용, 실물 Run·최대 부하·장시간 무손실 미검증. 운영 환경, 기존 자료 및 공개 저장소 변경 없음.

## 변경 기록 · 2026-12-28 10:23 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev78 790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7 공개 자료 정리. HYHero/1222-mission-20261224-181020 커밋 6efa93006588de9ec681d5e9170e9e88ee27b7c4. 기존 18개 파일은 runs/2026-12-24/18-10-20_KST_790b79e6/에 보존하고, 기존 videos/ 4개 주소 유지. 루트 README.md 및 runs.csv 추가·갱신, 로컬 state/hyhero-run-index/{README.md,runs.csv} 및 README.txt에 기록. 비로그인 공개 확인, 전체 해시·크기 대조와 색인·신구 영상·원본 범위 요청 HTTP 206 확인. 비전 87건 시각 일치 및 재투영 계산, LiDAR 정합 26건, 자세 1564건 확인. 전역·지역 비용 지도 및 후보 경로는 미수록. 로봇·운영 설정 변경 및 자동 전송 없음.

2026-12-28T10:39:23+09:00



## 변경 기록 · 2026-12-28 10:20 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 사용자 요청으로 1222_mission rev78 12/24 18:10 KST Operate 790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7 단일 회차 공개. Hugging Face HYHero/1222-mission-20261224-181020 커밋 4aeacd3e95e3aea724eefda46267fd832ab112a1. 18개 파일 총 2175798888 bytes. state/1222-mission-20261224-181020-790b79e6/{README.md,SHA256SUMS,camera_index.csv,videos/{demo,head,left,right}.mp4,raw/{media.bin,frames.jsonl,capture.json},replay/{header.json,plan.json,result.json,phases.jsonl,nodes.jsonl,samples.jsonl},operate/{activity.jsonl,last_attention.json}}. 로컬 중복 9개는 바이트 대조 후 /mnt/ssd/robotis-replica-lab-archives/demo/790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7의 동일 파일로 연결. 공개본에는 실제 파일 업로드. 별도 인증 경로 state/.hf-hyhero는 배포 대상 제외.

2026-12-28T10:39:23+09:00

카메라별 H.264 가변 프레임 간격 영상 생성 및 패킷 시각 대조(오차 3ms 미만). 헤드 2982장 중 추가 도킹 노출 30장, 왼손목 2755장, 오른손목 2776장. 원본 JPEG 8513장은 media.bin과 인덱스에 보존. 해당 세션의 Operate 17건과 녹화 구간 중 최종 attention 스냅샷 포함(파일 수정 시각으로 식별, 세션 ID 미내장). 노트북 녹화와 해당 시간대 미기록 rosbag 제외. 최종 업로더 응답 시간 초과 후 공개 API에서 전체 크기·해시 일치 및 비로그인 영상 4개·원본 범위 요청 HTTP 206 확인. 실물 및 운영 변경 없음.

## 변경 기록 · 2026-12-28 10:09 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 12/24 18:10 KST 1222_mission rev78 Operate 790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7. 5개 미션 지점 완료, 관찰점 복귀 실패. 원본은 정상이나 미완료 demo.part.mp4에 moov 누락. /mnt/ssd/robotis-replica-lab-archives/demo/790b79e6-daf4-4fe4-9ca9-6ea0628d0fd7/demo.mp4로 전체 재합성. runtime/demo_capture/render.py의 일회성 사본 사용. 추론 상태 표본 1,564개가 모두 Ready라 본 영상만 INFERENCE BT에 기록된 Load·Resume·Stop·Clear 명령 요청 및 결과를 표기. 실제 추론 상태 전환 시점은 미확인. H.264 무음 1280x720 10 fps, 392.9초, 115855598 bytes. ffprobe 및 FFmpeg 3929프레임 전체 디코드 성공 후 해당 폴더의 미완성 파일·pending 정리, 원본 및 Replay 유지. 임시 도구와 컨테이너 제거.

2026-12-28T10:39:23+09:00

진단 녹화 한도 복구 — 실험 Cyclo·SG2 정지 상태 확인 후 cyclo_intelligence/docker/scripts/replica_run_rosbag.py의 archive()와 ./lab bag-offload 실행. cyclo_intelligence/docker/workspace/logs/mission_rosbags의 20261224T055633Z_ad19af24 종료 자료(MCAP 86개, 메시지 7055669건, 부속 4개)를 /mnt/ssd/robotis-replica-lab-archives/mission_rosbags/20261228T010746Z_945cda67/에 이전. 4295748754 bytes, SHA256 검증 및 동기화 후 eMMC 사본 정리, 활성 한도 사용량 0/4 GiB. 기존 SSD 보관본은 다른 세션이라 보존. 로봇·운영 환경·상시 코드 변경 및 자동 기동 없음.

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/replica_core_check.py

2026-12-24T18:00:34+09:00

내용 변경 관측 · SHA256 6aaf2f19f1b2afde4fbffbdc4f092478fd180646b962c3268951c2c62606fbb2

[수집 파일](updates/files/6aaf2f19f1b2afde/cyclo_intelligence/docker/supervisor_api/replica_core_check.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/mission_navigation.py

2026-12-24T18:00:34+09:00

내용 변경 관측 · SHA256 dbeac8e670868671d87617a190807193dea5a059064936b9be08f1269da71be6

[수집 파일](updates/files/dbeac8e670868671/cyclo_intelligence/docker/supervisor_api/mission_navigation.py)

## 변경 기록 · 2026-12-24 17:58 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission Operate d0b20766-311f-48a5-b8ea-40cff8577908, 17:51:59 KST 3회 승인 뒤 Navigation not ready. Map check process timed out. 두 번째 GetMap이 map_server에 기록되기 전 단기 프로세스의 13초 제한 만료. 당시 정확한 정지 지점은 미확정.

2026-12-24T18:00:34+09:00

cyclo_intelligence/docker/supervisor_api/{autonomy_session.py,replica_core_check.py,observation_run.py,mission_navigation.py}, README.txt — 시작 판단의 서로 다른 영상 연속 3회 및 개별 코어 확인 유지, 5초 카운트다운과 추가 5장 검사 제거. 고정 1222 Operate는 Qwen 종료 확인 후 미션 출발과 관찰점 복귀 시 기존 노드·TF 버퍼·단일 executor를 공유하고 임시 구독과 클라이언트만 정리. 기존 8초 예산 내 첫 지도 조회 2.5초, 통신 시간 초과·빈 지도에만 1회 재시도. 지도 불일치·목표 범위·위치추정 및 충돌 기준 유지. 출발 직전 중지·상태 변경·미션 변경 확인. 최초 Operate 시작 전 노드가 없는 시점과 일반 수동 Run의 별도 검사 경로 유지.
실험 무네트워크 컨테이너에서 ROS 콜백 서명 오류 수정 후 Fast DDS 빈 지도 및 Zenoh GetMap 2.8초 지연 재시도 각 1회, 두 번째 검사, 잘못된 지도·경계 거부, 중지 및 구독 정리 확인. 관련 테스트 158 통과. 실험 API 유휴 상태에서 소스 일치 확인 후 supervisor_api만 재시작 및 정상 응답 확인. 테스트 전용 파일·컨테이너 제거. 실제 로봇 미션 미실행.
사용자 요청으로 /mnt/ssd/robotis-replica-lab-archives/demo/d0b20766-311f-48a5-b8ea-40cff8577908/media.bin (917121942 bytes)만 합성 완료 후 삭제. demo.mp4와 Replay·이벤트·메타데이터 보존. 원본으로 다시 합성 불가.

## 변경 기록 · 2026-12-24 17:41 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission 고정 관찰점 Operate에서 Canvas Replay와 SSD 기록 누락. Operate는 수동 Canvas Run과 실행 경로 및 세션 파일이 달랐고, 기존 관찰 모델이 미션 진행 중에도 개입했다. 운영 환경 변경 없음.

2026-12-24T17:45:14+09:00

cyclo_intelligence/docker/supervisor_api/{app.py,autonomy.py,autonomy_session.py,autonomy_routes.py,observation_run.py,canvas_run.py,canvas_replay.py} — 실험 room_yw_1208_crop/1222_observation/1222_mission 단독 고정 계획만 공유 실행기 사용. 도착·자세 확인 후 관찰, 3회 확인과 5초 재판정 유지, Qwen 종료 확인 후 미션과 복귀 진행. 복귀 후 관찰 재개. 실패 시 반복 중단. Operate 단일 제어권, 수동 pause/resume/stop 및 Nav2 충돌 검사 유지. 회차별 run_id와 Replay에 관찰, 실제 BT, 복귀 기록.
runtime/demo.py, runtime/demo_capture/{capture.py,render.py}, cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py — 기존 수동 기록 외 .autonomy_session.json demo_run_id 및 Operate 상태 연동, 도킹 측정 및 판정 이벤트 포함, 실행 중 합성 보류. 실험 supervisor_api 및 demo만 유휴 시 반영, 대기 상태 확인. 실물 운행 없이 분리 모의 시험 및 관련 서버 테스트 총 210건 통과, 임시 H.264 합성 확인.
cyclo_intelligence/orchestrator/ui/src/features/{autonomyCanvas/components/{OperateRunPanel.js,OperateDrawer.js,OperateExperience.css,workspace/AutonomySceneSurface.js,workspace/OperateStageHud.js},autonomyCanvas/hooks/useAutonomyOperation.js,mapWorkspace/hooks/useMissionBtLayerComposition.js,missionCanvas/components/run/RunReplay.js} — Operate 관찰과 실행 패널 전환, BT 실행 중 250ms 상태 조회, 실행 XML과 활성 노드 표시, Replay 관찰 이벤트와 상세 정보, Operate에서 이력 열기. 초기 패널 관련 UI 테스트 45건 통과.
cyclo_intelligence/orchestrator/ui/src/{App.js,components/BrowserTabRecorder.js,features/mapWorkspace/components/RuntimeControlsHud.js}, README.txt — 탭 녹화는 두 실행 화면에서 사용자 동의 후 별도로 시작. 현재 탭 캡처 핸들 확인, 오디오 제외, WebM VP8 우선 4 Mbps 목표 24fps, 512 MiB 도달·공유 중지·수동 종료 시 노트북 저장. Run이나 ROS 통신과 독립, 새로고침 전 저장 필요. 노트북 실공유 및 실제 미션 검증 미실시.
17:43 KST 배포 — cyclo_intelligence/orchestrator/ui/replica-build/{index.html,asset-manifest.json,static/css/897.2fb9e538.chunk.css,static/js/{main.e83a3cfb.js,main.e83a3cfb.js.LICENSE.txt,897.0643c246.chunk.js,main.11023bf0.js,main.11023bf0.js.LICENSE.txt,897.5a458cdc.chunk.js}}. 최종 탭 녹화 빌드 성공, 실험 nginx 정적 파일 반영 및 17080 main.11023bf0.js 일치 확인. 기존 탭용 이전 번들은 유지. 별도 실물 기동·주행 없음.

## 파일 변경 · runtime/demo_capture/capture.py

2026-12-24T17:40:03+09:00

내용 변경 관측 · SHA256 2ce34c6c42f642a55d69f80b80b470d4f20bc72c638a4893bcddc367f4ee89d2

[수집 파일](updates/files/2ce34c6c42f642a5/runtime/demo_capture/capture.py)

## 파일 변경 · runtime/demo_capture/render.py

2026-12-24T17:34:54+09:00

내용 변경 관측 · SHA256 aa55cd5a7d00396daf7c01d363f2d570d6b77ab0ca47427c442aa0e615e6101f

[수집 파일](updates/files/aa55cd5a7d00396d/runtime/demo_capture/render.py)

## 파일 변경 · runtime/demo_capture/capture.py

2026-12-24T17:34:54+09:00

내용 변경 관측 · SHA256 a26913959d9568e342be2ae444e5469b5154c994f107150e300528cccf6547ca

[수집 파일](updates/files/a26913959d9568e3/runtime/demo_capture/capture.py)

## 파일 변경 · runtime/demo.py

2026-12-24T17:34:54+09:00

내용 변경 관측 · SHA256 1d9ebd45d4571624cffc2b494eef9479304155987693b2bde21f514994664109

[수집 파일](updates/files/1d9ebd45d4571624/runtime/demo.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py

2026-12-24T17:34:54+09:00

내용 변경 관측 · SHA256 4d69ff3dfc681b9ab2664f4b7776b0be6f7771e65e84a4d8fbb4607eb5dbbf02

[수집 파일](updates/files/4d69ff3dfc681b9a/cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_run.py

2026-12-24T17:34:54+09:00

내용 변경 관측 · SHA256 2eb77ba9741db565eae6d74fd850aad1393c4a7d18df3a67fba0b26473f85ca6

[수집 파일](updates/files/2eb77ba9741db565/cyclo_intelligence/docker/supervisor_api/canvas_run.py)

## 파일 변경 · runtime/demo_capture/render.py

2026-12-24T16:53:54+09:00

내용 변경 관측 · SHA256 861b1da517337e629323206086c2a7e6029b9504ba3bc59965b105516cdeee8e

[수집 파일](updates/files/861b1da517337e62/runtime/demo_capture/render.py)

## 파일 변경 · runtime/demo_capture/capture.py

2026-12-24T16:53:54+09:00

내용 변경 관측 · SHA256 94bca9f0a2a7219364a8da4e6b2f892698e1c65dde3ff3d6c74a32662602791c

[수집 파일](updates/files/94bca9f0a2a72193/runtime/demo_capture/capture.py)

## 파일 변경 · runtime/demo.py

2026-12-24T16:53:54+09:00

내용 변경 관측 · SHA256 daefeaca85c0ec05d25517b908dd53b7e28d114056e0097c6f2ba7945cae343e

[수집 파일](updates/files/daefeaca85c0ec05/runtime/demo.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py

2026-12-24T16:53:54+09:00

내용 변경 관측 · SHA256 46080d03025ab8bfd87ec05fded83137334c6a8c6640e53ab01e772b2488accf

[수집 파일](updates/files/46080d03025ab8bf/cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py)

## 변경 기록 · 2026-12-24 16:49 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission 등 수동 Mission Canvas Run 시 노트북 UI 지연과 독립된 로봇 시각 기준 데모 녹화 요청. 사용자가 2026-12-24 별도 승인한 /mnt/ssd/robotis-replica-lab-archives/demo 신규 폴더에만 저장. 운영 환경과 기존 마운트 변경 없음.

2026-12-24T16:53:54+09:00

lab, runtime/demo.py, cyclo_intelligence/.replica_demo_enabled — ./lab demo-on 으로 실험 robotis_1022_replica-demo 대기 활성화. host 모드 ./lab start 때 활성 플래그 유지, ./lab stop과 함께 종료. ./lab demo-status, ./lab demo-off 지원. 실험 Cyclo 기존 이미지, 재시작 정책 no, CPU 1코어 한도 nice 12, 메모리 1536MiB, 카메라 장치·Docker 소켓 없음. 소스·navigation·실험 Zenoh 라이브러리 읽기 전용, 실험 도메인 88. 별도 호스트 서비스나 bringup 자동 시작 없음.
runtime/demo_capture/capture.py — .canvas_run.json 및 소유 상태 확인 후에만 ZED 좌측·양 손목 기존 압축 데이터와 도킹 상태를 구독. 센서 큐 깊이 1, 비동기 저장 큐 48건, 수신이 밀리면 녹화 프레임만 버림. 헤드 약 10fps, 손목 약 8fps 목표, 도킹 원본 노출 추가 확보. Run별 media.bin, frames.jsonl, capture.json, 기존 Canvas Replay 이벤트 사본. 원본 6GiB/Run, 전체 목표 30GiB, 남은 공간 20GiB 보호, 자동 삭제 없음. 직접 Canvas Run에 한정, Operate·개별 BT·대기 영상 제외. 한도에 이르거나 녹화기를 중도 정지하면 불완전한 원본만 남을 수 있음.
cyclo_intelligence/orchestrator/orchestrator/bt/docking/{runtime.py,table_runtime.py,basket_runtime.py} — 실험 녹화 플래그와 수동 Run이 있을 때 기존 상태 메시지에 등록된 pose, K, TF, 목표와 기준점 또는 Basket의 동일 스캔 기반 두 직선·교시값·base_link 점 최대 200개 추가. 서보 명령 및 허용치 그대로. runtime/demo_capture/render.py — 종료 후 비동기 1280x720 H.264 무음 10fps demo.mp4 합성. 실제 센서 시각이 일치하는 영상에만 측정·목표 투영, LiDAR 측정·목표선, 지도 좌표 궤적, BT·추론 상태. 다음 Run 또는 Operate가 시작되면 합성 연기.
검증 — ./lab demo-status ON 대기, Run API idle, SSD 임시 쓰기·자동 정리 확인. 별도 일회성 실험 컨테이너 4초 수신 표본 head/left/right/scan_right 30/31/30/119, 큐 손실 0, Zenoh 스케줄 우선순위 경고 1건. 실제 녹화에서는 우측 스캔을 중복 구독하지 않고 Basket이 사용한 점을 재사용. 격리 모의 녹화·합성과 ffprobe H.264 1280x720 10프레임 1초 확인. 실험 코드 모의 발행 대상에 비전·LiDAR·비활성 분기 통과. 테스트 컨테이너·자료 정리. 실물 미션·구동 없이 활성화, 첫 실제 Run의 부하·동기화·완성본 검증 전.

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py

2026-12-24T16:48:51+09:00

내용 변경 관측 · SHA256 8782de7f32befcae0dd62275e2a60e074fd9ebad4677124c958f1d28b7145c0c

[수집 파일](updates/files/8782de7f32befcae/cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py

2026-12-24T16:48:51+09:00

내용 변경 관측 · SHA256 955a3f8a598535eea9c617b05b48a14af208984de220f58f30e1dd947ffc4d20

[수집 파일](updates/files/955a3f8a598535ee/cyclo_intelligence/orchestrator/orchestrator/bt/docking/runtime.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/basket_runtime.py

2026-12-24T16:48:51+09:00

내용 변경 관측 · SHA256 e7a274a16055c7abc18a087f9310eea3b39c02e97684df570b30a6926434822f

[수집 파일](updates/files/e7a274a16055c7ab/cyclo_intelligence/orchestrator/orchestrator/bt/docking/basket_runtime.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/replica_core_check.py

2026-12-24T16:33:24+09:00

내용 변경 관측 · SHA256 0ffbc2115de6161f24948a6fa5c7808bdd3df3f4c140c8e80352afd23a9ac46d

[수집 파일](updates/files/0ffbc2115de6161f/cyclo_intelligence/docker/supervisor_api/replica_core_check.py)

## 변경 기록 · 2026-12-24 16:32 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_observation에서 16:30:33~35 KST 왼쪽 헤드 실측 프레임 3장, 정지 자세 lift -0.12159. Qwen3.5-2B 독립 판정 3회 start(9.608/9.138/8.738초), cyclo_intelligence/docker/supervisor_api/replica_core_check.py 검사 3회 허용, autonomy_confirmation.py 3/3. 실행기를 연결하지 않고 16:31:48부터 실제 카메라로 5초간 재검사 통과. 종료 시 카메라 구독 재생성 경고가 1회 출력됨. 실제 Autonomy idle, 내비게이션 꺼짐. 모델 검증 세션 정상 종료, 임시 사진 삭제. Run·로봇 명령·설정 및 코드 변경 없음.

2026-12-24T16:33:24+09:00



## 변경 기록 · 2026-12-24 16:19 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_observation에서 휴지가 아직 남은 롤이라는 사용자 확인 후 16:15:24~26 KST ZED 왼쪽 사진 3장으로 실제 Qwen3.5-2B와 기존 기준검사 확인. 정지 상태, head 0.309864 / 0.006136, lift -0.12159. 모델은 세 번 모두 start로 오인(9.879, 9.007, 8.708초)했으나 같은 프레임의 matches_core가 모두 false로 거부. action_allowed=false, 3회 중 유효 표 0, 실제 Run 없음. 임시 사진·메타데이터와 검증용 Qwen 세션은 정리. 기존 관찰 기준 사진 보존.

2026-12-24T16:23:04+09:00

cyclo_intelligence/docker/supervisor_api/{autonomy_session.py,replica_core_check.py} — room_yw_1208_crop, 1222_observation_9421d0a7에서 1222_mission 자동 시작에만 3회 승인 뒤 5초 대기 추가. 기존 Operate 결과의 block_reason에 남은 초 표시, 매초 카메라 원본의 시각 증가·최근 1초 및 빈 심 형상 재확인. 중단·일시정지·상황 버전 변경·영상 불일치 때 이전 승인을 폐기. 이후 기존 경로 확인과 동작 전 감독 검사 유지. 직접 Run, 타 지점 및 관찰 계획 rev3, 미션 파일 변경 없음.
모의 검증 — 관찰 실행 경로에서 연속 승인 후 5.054초에 미션 진입, 5→1초 상태 확인, 대기 중 롤 교체·일시정지·문맥 변경·정지·영상 누락·오래된 영상 6개 모두 미진입. 기존 ControllerTests / ConfirmationTests 16건 통과. 실험 Supervisor API만 재시작해 적용, 전후 관찰 설정 일치, Autonomy와 판정기 idle 확인. 실물 구동 없음. 대기 중 형상 검사는 사람 감지용이 아니며 실제 첫 동작 시점은 후속 점검 소요 시간에 따라 늦어질 수 있음.

## 변경 기록 · 2026-12-24 16:05 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_observation 고정 시점의 1222_mission 시작 조건 반대 사례 점검. 보관 중인 cyclo_intelligence/replica_table_dock/targets/papertowel/{left.png,approach.png} 두 장에서 Qwen 2B가 나무 홀더 기둥을 빈 심으로 오인해 start 제안. 조건을 더 길게 바꾼 모의 시험은 양성 2장도 wait, 일부 음성 start여서 기각. 저장한 rev78 조건은 유지.

2026-12-24T16:06:34+09:00

cyclo_intelligence/docker/supervisor_api/{replica_core_check.py,reasoning.py} 및 cyclo_intelligence/docker/workspace/.replica-observation/1222-observation-20261224-lift.jpg — 실험 room_yw_1208_crop, 1222_observation_9421d0a7, 미션 UUID 37ef7755-c7fe-4c45-8dd2-bbb786484c9c에 한정. Qwen의 start에만 같은 1280×720 왼쪽 원본으로 하단과 받침 상관도 0.65 이상, 저채도 폭 16~27px, 윗구멍 상관도 0.55 이상을 함께 요구. 위치 편차와 ±10% 배율 허용. 불일치·누락 시 action_allowed=false 및 block_reason, 확인 횟수 초기화. Qwen이 wait일 때 승격하지 않음. 15초 판정 기한 유지. 참조 원본은 실험 evidence의 새 리프트 JPEG와 동일.
실제 GPU 판정과 대조 검사 종합 — 저장된 빈 심 2장 모두 허용(8.51/8.66초), 기둥 2장 모두 거부, basket/waypoint_capture/left.png의 새 롤 2개는 wait. 누락·손상된 이미지 차단, 다른 지점 제외 및 연속 횟수 리셋 확인. 같은 관찰점에서 홀더에 새 롤·일부 사용한 롤이 꽂힌 경우와 사람 유무, 실제 이동·복귀 정밀도는 미검증. 시각 판정은 안전 장치가 아님. 실험 Supervisor API에 적용, 17080 모델 목록과 계획 rev3 재조회, 미션 rev78 및 XML 7개 불변 확인. 검증용 Qwen 정상 종료, 전용 이미지·모델만 보존. 실제 실험 SG2·GR00T와 운영 환경에 정지 또는 동작 명령 없음.

## 파일 변경 · runtime/qwen_server.py

2026-12-24T16:01:24+09:00

내용 변경 관측 · SHA256 1e8573cba12d08e0b077abf958442bfa39a0055a1647f7df274efd118fc06df7

[수집 파일](updates/files/1e8573cba12d08e0/runtime/qwen_server.py)

## 파일 변경 · runtime/control.py

2026-12-24T16:01:24+09:00

내용 변경 관측 · SHA256 c7fe2b85bfa87467a463a7e8c0bc43a7509320df2b300d50c407390ebab8e9d6

[수집 파일](updates/files/c7fe2b85bfa87467/runtime/control.py)

## 변경 기록 · 2026-12-24 16:00 KST [페이퍼타월] — 실험 전용 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission 관찰 복귀 자세 변경 및 Jetson Qwen 2B 구성. 사용자가 리프트를 조정한 뒤 15:51:21 KST 왼쪽 헤드 원본과 센서값을 evidence/1222-observation-20261224-lift.{jpg,json}에 보관. 기존 촬영과 odom 변화 0, 3.5초 동안 속도 0 및 리프트 변동 0.00001. cyclo_intelligence/docker/workspace/navigation/maps/room_yw_1208_crop/autonomy.json rev2→3에서 1222_observation 도착·복귀 공용 JointControl의 lift_position만 -0.04430→-0.12158. 기존 위치·나머지 18개 목표·1222_mission rev78 유지. 실제 트리 모의 로드와 판정·행동 실행기 대체 검증에서 3회 연속 start 후 5개 경유지, 같은 위치와 새 자세 복귀, 관찰 재개 통과. 실제 주행·관절 명령 없음.

2026-12-24T16:01:24+09:00

실험 UI에는 Qwen 목록이 있으나 Jetson 서버와 가중치 미설치. /mnt/ssd/robotis-main-lab-models/.qwen/hub/models--Qwen--Qwen3.5-2B/snapshots/15852e8c16360a2fea060d615a32b45270f8a8fc/에 추론 파일과 라이선스 11개 검증 저장. 모델 가중치 4,548,221,488 bytes SHA256 및 나머지 원격 Git blob 해시 대조. runtime/qwen/Dockerfile에서 기존 실험 CUDA 이미지 local/1022-replica:groot_server-20261208 기반 독립 패키지 층과 복제본 qwen_engine 사용. 빌드 명령 docker build --pull=false -t local/1022-replica:qwen-2b-20261224 -f runtime/qwen/Dockerfile cyclo_intelligence/cyclo_brain/policy/qwen . 마지막 마침표는 문장 부호. torch 2.10.0, transformers 5.3.0, BF16 SDPA, 단일 서버, HF 오프라인.
runtime/qwen_server.py, runtime/control.py, lab — 전용 소켓에서 명시적 start/stop/status만 허용. 서버 robotis_1022_replica-qwen, 127.0.0.1:17110, SSD 모델 디렉터리만 읽기 전용, 자동 재시작 없음, 종료 시 컨테이너 정리. lab stop에도 포함. cyclo_intelligence/docker/supervisor_api/{app.py,reasoning.py,reasoning_models.py} — 실험 환경 표식으로 전용 서버와 로컬 포트 및 보유한 2B 기본 모델만 연결. 기존 UI와 15초 유효시간 및 3회 확인 유지. 실제 사진으로 진행 중 감독 응답 153토큰 17.255초 만료 재현, 2B 판정 근거를 간결하게 요청하여 동일 입력 7.891초. 실험 UI 제어 서비스와 실험 supervisor_api만 재로딩. 첫 시험 중 API 추가 재시작으로 502 발생 후 동일 서버 연결 확인, 정상 stop 후 새 콜드 스타트에서 ready 확인. GPU 모델 할당 약 4221MiB. 원래 환경 조건의 test_reasoning·test_reasoning_models 45건 통과. ROS 없는 모의 테스트에서 카메라 스레드 rclpy 부재 경고. 최종 독립 판정기로 새 자세 사진에서 patrol continue 5.405초·1222 start 8.717초·mission continue 8.072초·미션 완료 이력과 같은 빈 심이 보일 때 start 8.741초. 실기 동작 및 GR00T 동시 부하 미검증.

## 변경 기록 · 2026-12-24 15:55 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev77 및 수동 Mission Canvas Run. Auto/구간 preload 실행에서 원본 XML 순번과 TravelWithTask 추가 후 bt_N 불일치. 실제 Basket_Docking bt_7이 Basket_inference_endpose로 보였음. 이번 작업은 표시·관측에만 한정. 저장 미션과 실행 순서, 주행·도킹 기준, 모델 설정은 유지.

2026-12-24T15:56:14+09:00

cyclo_intelligence/docker/supervisor_api/{canvas_run.py,canvas_runtime.py,canvas_replay.py} — Run마다 실행 XML을 방문 순서로 고정, GET /canvas-run/tree/{rid}/{index}, /history 및 /history/{rid} 조회, 상태 응답에 해당 방문의 활성 leaf ID 추가. 시작/내비게이션/BT/일시정지/재개/종료와 map→base_link TF·/bt/table_docking/status·/task/inference_status 4 Hz 표본(최대 14,400개)을 docker/workspace/navigation/.canvas_replay/<run_id>에 저장. 1 GiB 미만 남으면 새 기록 생략.
cyclo_intelligence/orchestrator/orchestrator/bt/{bt_node.py,canvas_trace.py} — 감독되는 실험 Run에만 노드의 첫 tick·성공·실패·예외·reset 기록, 병렬 활성 집합과 monotonic_ns 사용. 4096건 비차단 큐와 별도 파일 쓰기 스레드, 노드 이력 8 MiB 한도. 기록 경로 장애 시 실시간 강조 및 이력이 누락될 수 있음. 영상·원본 LiDAR 추가 구독 및 영상 인코딩은 적용하지 않음.
cyclo_intelligence/orchestrator/ui/src 아래 features/mapWorkspace/hooks/{useCanvasRun.js,useMissionBtLayerComposition.js}, components/navigation/MissionBtRunView.js, utils/btTreeParser.js, features/missionCanvas/components/run/{RunSessionPanel.js,RunReplay.js,RunReplay.css} — 실제 실행 XML과 해당 방문 ID를 결합, BT 실행 중 상태 조회 응답 후 간격 250ms. 읽기 전용 Replay 창과 블록/실패 탐색, 동시 실행, 지도 좌표 이동 궤적·오차·추론 표시. README.txt에 사용법·보관 한도 기록.
검증 — docker/supervisor_api/test_canvas_replay.py 등 28건, UI useMissionBtLayerComposition.test.js·RunReplay.test.js 등 49건 통과. 장치·네트워크 없는 일회용 환경에서 1222_mission의 비어 있지 않은 선택 31가지 × auto/saved 2개, 실행 트리 10종의 노드 118개 ID·이름 대조 일치. 합성 TF·도킹·추론·활성 ID·중단 이력, 동시 이벤트 단계 이동, GET 전용 확인. Run/Operate 유휴·Nav2·BT down 확인 후 실험 supervisor_api만 재시작, nginx --install-ui-only로 replica-build/{index.html,asset-manifest.json,static/css/3.554fff19.chunk.css,static/js/{main.5403e05b.js,main.5403e05b.js.LICENSE.txt,3.c19b4e9c.chunk.js}} 배포. 17080 정적 파일 해시 및 history 200 빈 목록 확인. BT는 다음 수동 Run에서 적용. 재기동·실물 주행·실추론·노트북 화면 검증 없음. 운영 변경 없음.

## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/features/missionCanvas/components/run/RunSessionPanel.js

2026-12-24T15:50:59+09:00

내용 변경 관측 · SHA256 db3f824a6bc9bc243bd819f14b401f729da9ced25f26a6996fb0d41e5fa31e29

[수집 파일](updates/files/db3f824a6bc9bc24/cyclo_intelligence/orchestrator/ui/src/features/missionCanvas/components/run/RunSessionPanel.js)

## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/features/mapWorkspace/hooks/useCanvasRun.js

2026-12-24T15:50:59+09:00

내용 변경 관측 · SHA256 2505e63bcad17531fedc7d1b897edb0d8eeff9d223f654038cdccb4a71509a8d

[수집 파일](updates/files/2505e63bcad17531/cyclo_intelligence/orchestrator/ui/src/features/mapWorkspace/hooks/useCanvasRun.js)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/bt_node.py

2026-12-24T15:50:59+09:00

내용 변경 관측 · SHA256 b89879547e80426f62ecb119f8c9e39dac48a7513088421d6521b613e2e85004

[수집 파일](updates/files/b89879547e80426f/cyclo_intelligence/orchestrator/orchestrator/bt/bt_node.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_runtime.py

2026-12-24T15:50:59+09:00

내용 변경 관측 · SHA256 4ec87b5b3098a5fbd336a22141ef7708a67d7e166ff5adbc07d114980697dfb7

[수집 파일](updates/files/4ec87b5b3098a5fb/cyclo_intelligence/docker/supervisor_api/canvas_runtime.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_run.py

2026-12-24T15:50:59+09:00

내용 변경 관측 · SHA256 3011df83a8e5642f3decbcc41f7a5162f63a6890ee337f775ea3a163bbbc7577

[수집 파일](updates/files/3011df83a8e5642f/cyclo_intelligence/docker/supervisor_api/canvas_run.py)

## 변경 기록 · 2026-12-24 15:44 KST [페이퍼타월] — 위 1222_observation 추가 검증. 저장된 계획 rev2와 미션 rev78을 실험 AutonomyController에 읽고 카메라 판정 및 모든 주행·동작 실행기를 모의 객체로 대체. wait → start 2회 → unknown에서 미션 미시작, 이어 start 3회 후 5개 경유지 수행 1회, 같은 위치와 자세 복귀 및 wait 관찰 재개 확인. 실제 API에서 왼쪽 헤드 카메라 토픽 및 Autonomy·판정기 idle 재확인. 테스트 전용 파일 없음.

2026-12-24T15:45:51+09:00



## 변경 기록 · 2026-12-24 15:43 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission 실행 전 지정 위치에서 빈 심을 판별하기 위한 고정 관찰 설정. 장애 Run이 아닌 신규 설정. 실험 Autonomy·Canvas 유휴 상태에서 기존 API로 저장.

2026-12-24T15:45:51+09:00

evidence/1222-observation-20261224-1536.{jpg,json} — 15:36:40 KST ZED 왼쪽 원본, 1.8ms 차이의 관절 19개, 정지 상태, 참조 스캔·계산 근거와 미션 XML 해시. 당시 map→base_link가 없어 odom을 지도 위치로 쓰지 않고 ai_worker/ffw_navigation/maps/room_yw_1208_crop.pgm과 정지 중 스캔 8개를 전역 대조해 정밀 정합. 지도 X -2.30512m, Y 2.93023m, yaw -1.387969rad. 점-지도 장애물 거리 중앙값 2.13cm, 10cm 이내 93.53%. 위치의 절대 오차 보증 아님.
cyclo_intelligence/docker/workspace/navigation/maps/room_yw_1208_crop/{spots.json,autonomy.json} — 기존 4지점 보존, 1222_observation_9421d0a7 추가. 계획 rev2 fixed, 도착 시 JointControl 5s로 양팔·그리퍼·머리·리프트 복원, 1s 안정 후 1222_mission만 관찰, 3회 연속 확인, 종료 후 동일 지점 복귀. 좌우 관찰 전환은 이 계획에서 사용하지 않음.
cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json — rev77→78 description·start_condition만 작성. 원형 받침의 맨 심이 똑바로 있고 사람이 없을 때만 시작, 새 롤·일부 남은 롤·받침 기둥만·가림·사람/손·불확실 시 대기. XML 7개 해시 동일.
검증 — 실험 17080 조회, 실행용 관찰 트리 모의 로드 시 관절 19개 오차 1e-8 미만. 실행기의 판정 입력에 1222_mission rev78만 포함, 5개 경유지 작업 트리 검사 통과, 같은 프레임 중복·wait·unknown·차단 시 연속 확인 불성립 검증. 지도 Localize 및 실제 복귀 오차 확인 필요. 설정은 저장 완료, 복제판에 Jetson용 Qwen 실행 이미지·가중치가 없어 시각 판정 자체는 미검증. 실물 명령·미션·Autonomy 실행과 운영 환경 변경 없음.

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-24T15:40:44+09:00

내용 변경 관측 · SHA256 d51046556acfb4eaba879bc31dcc6a77c2a8dbc3be4e938c01496060026e309e

[수집 파일](updates/files/d51046556acfb4ea/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 변경 기록 · 2026-12-24 15:21 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. Mission Canvas → Mapping의 Head Teleop이 리더 조이스틱의 중립 명령을 필수로 기다려 리더가 꺼진 SG2에서 Activate head가 비활성. 실측 head_controller active, pitch 0.599786 rad, yaw 약 0, /leader/joystick_controller_left/joint_trajectory의 발행자 없음 및 head_controller 구독 확인. 리더 중계 입력 /leader/mission_canvas_head/joint_trajectory에는 리더 구독자가 없었음.

2026-12-24T15:25:24+09:00

cyclo_intelligence/orchestrator/ui/src/features/missionCanvas/lib/{jointTeleop.js,headTeleop.js}에서 명령 발신자 판별을 분리. 1초 관찰 후 리더 신호가 관찰되지 않을 때만 수동 활성화 시 SG2 입력으로 직접 전송. 리더 중립 신호가 있으면 종전 중계 방식 사용, 직접 조작 중 리더 등장 또는 타 명령 수신 시 해제. 이미 관찰한 리더의 신호만 끊기면 직접 제어로 자동 전환하지 않음. 관절 상태·컨트롤러 유효시간, 각도 및 속도 관련 설정, 작업 잠금 유지. 같은 경로 headTeleop.test.js, headTeleopRoslib.test.js 회귀 검사 추가.
머리·리프트 5개 스위트 39건 통과. 실제 17080 WebSocket은 구독 및 컨트롤러 상태 조회만 허용한 새 클라이언트에서 ready 확인. 실험 UI replica-build/{index.html,asset-manifest.json,static/js/{main.5cb84f7e.js,main.5cb84f7e.js.LICENSE.txt,771.f6ec6604.chunk.js}} 갱신 및 실험 nginx --install-ui-only 반영. 17080 HTML·main·771 HTTP 200, 빌드 해시 일치 확인. 현장 브라우저 조작 및 실제 관절 이동은 미검증. 컨테이너 재시작·운영 변경·로봇 명령 없음.

## 파일 변경 · runtime/groot_best.py

2026-12-24T14:28:34+09:00

내용 변경 관측 · SHA256 8afcc667632ca2de59353e0764d677aae2e64d9a5ddf5d7ee4298b170ea334dd

[수집 파일](updates/files/8afcc667632ca2de/runtime/groot_best.py)

## 변경 기록 · 2026-12-24 14:26 KST [페이퍼타월] — 저장 공간 정리. 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907 기준. 1222_mission rev77의 locals/*/main.xml 경로와 대조해 Core checkpoint-20000, Basket·Holder NoLetterbox checkpoint-16000 및 .tensorrt 유지. 미션 변경 없음.

2026-12-24T14:28:34+09:00

compose.private.json의 실험 cyclo 5개·groot 7개 모델 연결 제거, runtime/groot_best.py의 model_mounts와 이전 다운로드 고정 목록, README.txt 동기화. /mnt/ssd/robotis-main-lab-models 및 lerobot_source/docker/workspace/model/groot에서 Unified SF best_validation, RightArmOnly best_validation·final(하드링크 포함), 3Subtasks best_validation·checkpoint-100000, EmptyPaperTowelCore latest, holder5-groot-n17 checkpoint-16000과 대응 UI 폴더 삭제(SSD 68.59 GiB). 사용자 지정 /mnt/ssd/cyclo_intelligence/docker/workspace/model/groot/jongbob1918 하위 green_tea_bottle_pick 3개와 groot-task655-graspnet 2개 삭제(44.40 GiB). 운영 컨테이너·구성·다른 모델 변경 없음.
이전 /mnt/ssd/robotis-replica-lab-archives/mission_rosbags/{20261222T010110Z_0da57ea5,20261222T050326Z_6ae711df}의 DockingStart 실패 이벤트 10건과 SG2 로그 확인. MCAP 외 보조 자료 전부 및 manifest 2개를 evidence/rosbag-20261222-incident-logs.zip에 보존(원본 SHA-256 및 ZIP CRC 확인). 이전 보관본 두 개만 삭제, MCAP 177개 원본 재생 불가. 20261224T050614Z_fbc2dfb7의 manifest 해시 및 117개 파일 크기 유지. 진단 녹화는 비활성 상태 유지.
적용 전 Run/Operate 유휴 확인, 실험 Cyclo·GR00T만 compose.host.json과 함께 재생성. ./lab check, 17080 UI index 해시·GR00T 서비스 상태, 두 컨테이너의 모델 3개 경로·인덱스별 2개 가중치 조각, 미션 rev77 확인. 재생성으로 메모리상 마지막 Run 상태는 idle로 초기화. SG2·Worker·Router·운영 재시작 및 실제 추론·로봇 동작 없음. 사용자 요청으로 ~/.vscode-server/code-* 미사용 CLI 4개, ~/.codex/cache/remote_plugin_catalog 구 목록 2개 정리, 현장 APT 정리 결과 확인. 시스템 가용 18.93→19.47 GiB, SSD 33.14→154.21 GiB.

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-24T14:08:04+09:00

내용 변경 관측 · SHA256 531b9e0926449ddd18f31b04c48e1195524d9134518ecf4ddc154e9caed5fa29

[수집 파일](updates/files/531b9e0926449ddd/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml

2026-12-24T14:08:04+09:00

내용 변경 관측 · SHA256 d0fceddaeaee80ead44db3d692024c6472830a304bd3127855423196ff9cf7c8

[수집 파일](updates/files/d0fceddaeaee80ea/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml)

## 변경 기록 · 2026-12-24 14:07 KST [페이퍼타월] — 실험 전용 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev76→77, Run 6d75ff89-6108-4309-b6c6-29d521865daa에서 Bin 도킹·폐기 직후 basket_1 출발 전 경로 거부. 인접 장애물로 출발 칸 비용이 재상승하는 상황을 모의 재현했으며 실제 원본 스캔은 미보존.

2026-12-24T14:08:04+09:00

cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml — 실험 미션 API에서 Canvas 유휴 확인 후 bin_1 초기자세 복귀 다음에 BaseMove(Bin_Retreat, backward, 0.10m, 0.05m/s, 10s)와 WaitForFreshScan(Bin_Rescan, 5s)을 순차 추가. bin_1 단독 실행에도 적용. 같은 미션 mission.json과 상위 .revisions/1222_mission.revision은 API로 갱신. 두 블록 실험 설치 TreeLoader 모의 노드 로드, API 재조회, 나머지 XML 6개와 revision 외 manifest 불변 확인. 실제 이동·BT 실행·Nav2 및 운영 변경 없음.
진단 rosbag 4GiB 상한에 의한 기록 실패 해소. ./lab bag-archive로 cyclo_intelligence/docker/workspace/logs/mission_rosbags 내 종료 자료 3세션 및 부속 로그 117파일(4,295,060,453 bytes)을 /mnt/ssd/robotis-replica-lab-archives/mission_rosbags/20261224T050614Z_fbc2dfb7에 보관, SHA-256 검증·동기화 후 시스템 디스크 중복본만 제거. 원래 SSD 보관본 유지. 시스템 가용 약 19GiB, SSD 가용 약 34GiB. 새 녹화 시작이나 한도 변경 없음.

## 변경 기록 · 2026-12-24 14:02 KST [페이퍼타월] — 진단만. 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev76 직전 성공 Run 0a5eba18 직전의 6d75ff89-6108-4309-b6c6-29d521865daa. bin_1 도킹·폐기·초기자세 완료 11:05:28. basket_1 TravelWithTask의 ReturnToWaypoint에서 11:05:29.976~37.800, Wait 6회 후 status 6 / error 0, FollowPath 접수 전 실패. 11:05:59.125 같은 표시 좌표 재출발 후 11:06:04.794 도착, 11:06:30 Basket 도킹 성공.

2026-12-24T14:02:54+09:00

근거 실험 /var/log/{bt_node,ai_worker_navigation}/current, /canvas-run/status, cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/6d75ff89-6108-4309-b6c6-29d521865daa.json 및 orchestrator/orchestrator/bt/navigation/navigator.py, ai_worker/ffw_navigation/config/{bt/mission_approach.xml,navigation.yaml}, maps/room_yw_1208_crop.{pgm,yaml}. 09:15:57 진단 rosbag 4GiB 한도 도달, 사건 시각 원본 scan·비용지도 미보존. 개별 검사 응답·서비스 시간 초과 확정 불가.
실험 Worker f6245928ea71 Nav2 1.3.13, 격리된 일회용 컨테이너에서 정적 지도와 모의 TF로 계획·검사만 수행. (0.08,2.11)→(-0.316265,1.251425) 정적 지도 45개 경로점 2회 통과. 가장 가까운 점유 셀 중심 (0.465,1.997)에 합성 LiDAR 한 점 추가 시 첫 검사 통과 후 250ms 뒤 첫 경로 셀 (111,91) 비용 0→253 재현. yaw -0.298657 가정 후방 5·8·10·12·15cm 위치는 모두 2회 통과. 유력 가설은 Bin 밀착 위치의 비용 갱신에 의한 출발점 재차단. 후방 여유 확인 후 BaseMove 10cm 저속 이탈·새 스캔/비용지도 확인 권장. 임시 컨테이너 자동 제거, 로봇 이동·미션·설정·코드 변경 없음.

## Run 실패 · 1222_mission basket_1 6d75ff89-6108-4309-b6c6-29d521865daa

2026-12-24T11:07:14+09:00

basket_1: Waypoint task failed


[수집 파일](updates/files/2cd8c44fd41d7f01/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/6d75ff89-6108-4309-b6c6-29d521865daa.json)

## Run 실패 · 1222_mission papercore_1 1f091ac9-c844-4179-97c6-6e37a96f9ed9

2026-12-24T11:07:14+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/47c545934660f436/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/1f091ac9-c844-4179-97c6-6e37a96f9ed9.json)

## 도킹 진단 · 20261224T020220.185865Z_target_papercore_6f725b

2026-12-24T11:07:14+09:00

Docking feedback unavailable: ViSP inconsistent with tabletop: 399 edge sites, 5.05px RMS
ViSP inconsistent with tabletop: 399 edge sites, 7.82px RMS
ViSP inconsistent with tabletop: 399 edge sites, 5.54px RMS
ViSP inconsistent with tabletop: 399 edge sites, 6.20px RMS
ViSP inconsistent with tabletop: 399 edge sites, 5.56px RMS
ViSP inconsistent with tabletop: 399 edge sites, 5.21px RMS
ViSP inconsistent with tabletop: 399 edge sites, 4.65px RMS
ViSP inconsistent with tabletop: 399 edge sites, 5.13px RMS
ViSP inconsistent with tabletop: 399 edge sites, 5.87px RMS
ViSP inconsistent with tabletop: 399 edge sites, 5.05px RMS

[수집 파일](updates/files/a9cdfc06263b3115/cyclo_intelligence/docker/workspace/logs/table_docking/20261224T020220.185865Z_target_papercore_6f725b/report.json)

## 변경 기록 · 2026-12-24 09:34 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev76 bin_1 Run d9552a28-46b4-493f-963e-564822068661에서 Nav2 성공 후 35cm 진입 범위 초과. 저장 영상 재계산 39.55cm.

2026-12-24T09:39:24+09:00

cyclo_intelligence/replica_table_dock/papertowel.py 및 cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py — papertowel 접근 제어를 recycling_bin에도 연결. Bin은 기존 교시 고정점 4개·ViSP를 유지하고 전방 평면거리 (35,50]cm, 횡편차 14cm 이내, yaw 10° 이내에서 0.5초 내 연속 2회 관측 후 0.035m/s 이하, 전방 LiDAR 실측 및 3초 예상 경로 검사. 오도메트리 기준 55mm·4° 일관성, 800ms 정지 탐색과 500ms 제어 영상, 촬영 시각 TF 유지. 35cm 내 정지 명령과 새 관측 확인 후 기존 정밀 도킹(10mm·1°·0.7초 정착), 정밀 전환 후 원거리 복귀 금지. 관측 실패 시 재확인, 접근 거부 시 추정 오차 기록. Bin 시간 초과 시 다음 팔 블록 진행 금지. cyclo_intelligence/replica_table_dock/README.md에 조건과 기존 2.5px 예외 명시.
실험 Cyclo에서 기존 파이프라인 16/16 통과. 실패 원본 1장 재추정 및 모의 관측·오도메트리와 실제 속도 계산으로 39.55cm 저속 접근→34.8cm 정지→34.6cm 정밀 전환, 장애물·전방 미측정·범위·피드백 누락·시간 초과 거부, papertowel 전환 검증. 모의 reset 후 세대 번호를 수정해 검사 재실행. 최종 경계 왕복 회귀 및 파이프라인 15개 재확인. 컨테이너 소스 import 확인, 새 BT부터 적용. 임시 파일·ROS 발행·실물 이동·재시작 없음. 미션·Nav2·운영 환경 변경 없음. 실물 주행 중 연속 검출과 최종 정밀도 미검증.

## 파일 변경 · cyclo_intelligence/replica_table_dock/papertowel.py

2026-12-24T09:34:14+09:00

내용 변경 관측 · SHA256 0a2c7e858f4519b8b06d8e781ddc4714078cf190221ad25620df3a6525804a90

[수집 파일](updates/files/0a2c7e858f4519b8/cyclo_intelligence/replica_table_dock/papertowel.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py

2026-12-24T09:34:14+09:00

내용 변경 관측 · SHA256 a8cc49bff0ecf3476e5195aca41dac08d83bba2330c18c762e44edd46570b5c4

[수집 파일](updates/files/a8cc49bff0ecf347/cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py)

## 변경 기록 · 2026-12-24 09:30 KST [페이퍼타월] — 진단만. Cyclo feature-demo-prep 1807190 / Worker 463b907, 1222_mission rev76 bin_1 Run d9552a28-46b4-493f-963e-564822068661. 09:27:35 Nav2 성공, 09:27:42 recycling_bin 실패.

2026-12-24T09:34:14+09:00

cyclo_intelligence/docker/workspace/logs/table_docking/20261224T002741.918067Z_target_recycling_bin_a79180/{report.json,000_raw.png}, docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/{global.xml,locals/waypoint_3_2/main.xml}, orchestrator/orchestrator/bt/docking/{table_runtime.py,runtime.py}, replica_table_dock/papertowel.py 및 실험 Worker·Cyclo 로그 확인. 정지 탐색 6회 성공, 실제 확인 5회 모두 TF 첫 시도 성공, 4회 정밀 진입 범위 초과·1회 stand_rear_right 거부. 유효 제어 결과 없이 lost_timeout 3초 경과. 거부 당시 개별 XY/yaw는 미저장. 저장 1장과 교시 외부 파라미터로 재추정 39.55cm. 09:30 실험 도메인 88 무이동 수신 검증, 촬영 시각 TF 적용 7/8장 39.52~39.88cm, yaw -1.57~-1.33도. 현재 지도상 Nav2 접근점과 차이 2.23cm, 0.55도. 정밀 진입 35cm까지 거리 부족. Bin에만 제한된 접근 단계 및 정밀 재확인 검토 권장. 코드·미션·파라미터 변경, 재시작 및 이동 없음.

## Run 실패 · 1222_mission bin_1 d9552a28-46b4-493f-963e-564822068661

2026-12-24T09:29:05+09:00

bin_1: Waypoint task failed


[수집 파일](updates/files/7f9adacff04c1625/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/d9552a28-46b4-493f-963e-564822068661.json)

## 도킹 진단 · 20261224T002741.918067Z_target_recycling_bin_a79180

2026-12-24T09:29:05+09:00

Docking feedback unavailable: Outside the fine-docking approach range (0.35 m / 25 degrees)
Cannot verify fourth fixture: stand_rear_right

[수집 파일](updates/files/a2dc36dbafb05b29/cyclo_intelligence/docker/workspace/logs/table_docking/20261224T002741.918067Z_target_recycling_bin_a79180/report.json)

## Run 상태 · 1222_mission · d9552a28-46b4-493f-963e-564822068661

2026-12-24T09:29:05+09:00

revision 76 · bin_1: Waypoint task failed

## 파일 변경 · cyclo_intelligence/replica_table_dock/rails.py

2026-12-23T22:21:24+09:00

내용 변경 관측 · SHA256 c1658ef13994209fb4c0a8804ca661d5e30bfeee893e6ea916b9cf1f554c9ae0

[수집 파일](updates/files/c1658ef13994209f/cyclo_intelligence/replica_table_dock/rails.py)

## 파일 변경 · cyclo_intelligence/replica_table_dock/fixed_junctions.py

2026-12-23T22:21:24+09:00

내용 변경 관측 · SHA256 0441115e3243bbd03aff2b44e1596ee4ae4268849de240b536644636dbe55c78

[수집 파일](updates/files/0441115e3243bbd0/cyclo_intelligence/replica_table_dock/fixed_junctions.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py

2026-12-23T22:21:24+09:00

내용 변경 관측 · SHA256 09a8b63e583833964ceb0712ebece702f4fa197f3471e33451bf9b6f1830f2ac

[수집 파일](updates/files/09a8b63e58383396/cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py)

## 변경 기록 · 2026-12-23 22:20 KST [페이퍼타월] — Cyclo feature-demo-prep 1807190 / Worker 463b907 기반 실험 전용. 1222_mission rev76 bin_1 Run 0d16f1d3·e6b6c36c에서 Nav2 성공 후 정합 기한 초과 및 고정 교점 오차 2px 초과로 도킹 실패.

2026-12-23T22:21:24+09:00

cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py — recycling_bin도 별도 프로세스 1개에서 연속 정지 확인 후 최초 탐색 800ms, 탐색 후 새로 촬영한 영상으로만 500ms 내 재확인하고 촬영 시각 TF와 정지 상태 확인 후 이동. cyclo_intelligence/replica_table_dock/{fixed_junctions.py,rails.py} — Bin 고정점 4개를 모두 확보하고 ViSP 검증을 거치는 경로에서만 후보 최대 재투영 오차 2.0→2.5px, fixture_max_error_px 기록. 독립 네 번째 점·ViSP·XY 10mm·yaw 1도·최대 0.05m/s·LiDAR 검사 변경 없음.
실험 Cyclo에서 131341Z 실패 저장 영상 전체 탐색 6/6(60~73ms, ViSP 94점 RMS 3.08~3.21px), 다음 영상 재확인 5/5(29~36ms). 기존 032020Z 9/9는 2px·2.5px 결과 동일. 엄격 모드와 ViSP 실패 모의 시 거부 확인, 기존 test_table_docking_pipeline.py 16/16 통과. 실험 컨테이너의 변경 소스 import 확인, 다음 새 BT 실행부터 적용. 미션·Nav2·운영 환경 변경, 재시작 및 실물 주행 없음. 시간은 저장 영상 연산만 측정, 실시간 지연과 최종 위치 정밀도 미검증.

## 변경 기록 · 2026-12-23 22:16 KST [페이퍼타월] — Cyclo 1807190 / Worker 463b907 기반 1222_mission rev76 bin_1 진단. 349f5883·d526fe55는 Nav2 status 6/error 0, 후속 0d16f1d3·e6b6c36c는 22:13:03/35 Nav2 성공 후 recycling_bin 시각 도킹 실패. cyclo_intelligence/docker/workspace/logs/table_docking/20261223T1313*recycling_bin*/report.json 및 6장, cyclo_intelligence/orchestrator/orchestrator/bt/docking/{runtime.py,table_runtime.py}, cyclo_intelligence/replica_table_dock/{fixed_junctions.py,rails.py} 확인. 앞 도킹 7/7 기한 초과. 최신 7개 결과 중 3개 기한 초과·4개 교점 불일치, 실제 검출 오류 7개. TF 모두 첫 시도 성공. 저장 6장 실험 Cyclo 오프라인 재현 시 기본 교시 table_back_corner 2.15~2.32px, stand_rear_right 2.01~2.17px로 2px 초과. 별도 메모리상 진단 한정 2.5px 후보로 6/6 ViSP 94점 RMS 3.08~3.21px. 위치 정확도 실증 전. Bin만 조건부 후보와 정지 검색·새 영상 확인 분리 권장. 운용 코드·미션·허용값·로봇 상태 변경 및 주행 없음.

2026-12-23T22:21:24+09:00



## Run 실패 · 1222_mission bin_1 e6b6c36c-d97e-4b10-bc4e-030b691b649a

2026-12-23T22:16:14+09:00

bin_1: Waypoint task failed


[수집 파일](updates/files/588c75ce4e1255df/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/e6b6c36c-d97e-4b10-bc4e-030b691b649a.json)

## Run 실패 · 1222_mission bin_1 d526fe55-d4c2-4fc9-858a-ada1ce8d5a65

2026-12-23T22:16:14+09:00

bin_1: Navigation failed (action status 6, error 0)


[수집 파일](updates/files/c1ecce25bf2b2e03/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/d526fe55-d4c2-4fc9-858a-ada1ce8d5a65.json)

## Run 실패 · 1222_mission bin_1 349f5883-2e43-4607-8891-ed1e82e485d5

2026-12-23T22:16:14+09:00

bin_1: Navigation failed (action status 6, error 0)


[수집 파일](updates/files/a2393a1838f1cc49/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/349f5883-2e43-4607-8891-ed1e82e485d5.json)

## Run 실패 · 1222_mission bin_1 0d16f1d3-6606-4e78-805d-c3d7132e1f8c

2026-12-23T22:16:14+09:00

bin_1: Waypoint task failed


[수집 파일](updates/files/a1f354e16eda1183/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/0d16f1d3-6606-4e78-805d-c3d7132e1f8c.json)

## 도킹 진단 · 20261223T131341.970479Z_target_recycling_bin_3a87c3

2026-12-23T22:16:14+09:00

Docking feedback unavailable: Frame expired before vision completed
taught: Fixture intersections disagree / approach: Fixture intersections disagree

[수집 파일](updates/files/9e9d644ad1694d7a/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T131341.970479Z_target_recycling_bin_3a87c3/report.json)

## 도킹 진단 · 20261223T131310.044753Z_target_recycling_bin_b036f4

2026-12-23T22:16:14+09:00

Docking feedback unavailable: Frame expired before vision completed


[수집 파일](updates/files/7db1228227efe245/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T131310.044753Z_target_recycling_bin_b036f4/report.json)

## Run 상태 · 1222_mission · e6b6c36c-d97e-4b10-bc4e-030b691b649a

2026-12-23T22:16:14+09:00

revision 76 · bin_1: Waypoint task failed

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/navigation/navigator.py

2026-12-23T22:11:02+09:00

내용 변경 관측 · SHA256 60ff004c970c00720272b6e36e75c8e53db60cf2cd67b06ba20180849677e0cf

[수집 파일](updates/files/60ff004c970c0072/cyclo_intelligence/orchestrator/orchestrator/bt/navigation/navigator.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/mission_navigation.py

2026-12-23T22:11:02+09:00

내용 변경 관측 · SHA256 316f72032dd13218407ad43a99dbe065a628625cdce1e99a5b2383f9bddab20a

[수집 파일](updates/files/316f72032dd13218/cyclo_intelligence/docker/supervisor_api/mission_navigation.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_run.py

2026-12-23T22:11:02+09:00

내용 변경 관측 · SHA256 ca8a2b03055065fe36a3fda109f6c1929f2cd70fc82a6a21d3b68f0038514fbb

[수집 파일](updates/files/ca8a2b03055065fe/cyclo_intelligence/docker/supervisor_api/canvas_run.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/autonomy_runtime_operations.py

2026-12-23T22:11:02+09:00

내용 변경 관측 · SHA256 e563692f6096eaf45d75bd7c6886e6b489ae69979b0cfbaaefbce5b40b66ebb9

[수집 파일](updates/files/e563692f6096eaf4/cyclo_intelligence/docker/supervisor_api/autonomy_runtime_operations.py)

## 파일 변경 · ai_worker/ffw_navigation/config/navigation.yaml

2026-12-23T22:11:02+09:00

내용 변경 관측 · SHA256 c22e89a58ce62aa211f679483c2f44ad01fe55c229f1a65be2afd463f570abea

[수집 파일](updates/files/c22e89a58ce62aa2/ai_worker/ffw_navigation/config/navigation.yaml)

## 변경 기록 · 2026-12-23 22:10 KST [페이퍼타월] — Cyclo 1807190 / AI Worker 463b907 기반 실험 전용. 1222_mission rev76 bin_1 연속 경로 실패(1c0ab17d, 932109ac, db577926) 시 위치 추정 불일치 대응. ai_worker/ffw_navigation/config/navigation.yaml 및 실행 중 실험 /amcl 파라미터를 원자적으로 OmniMotionModel, update_min_d=0.10m, update_min_a=0.10rad, max_beams=80으로 변경하고 재조회. 실험 도메인 88, 17447, 미션·BT 유휴 및 odom 정지 확인. 첫 시도는 HTTP 확인 중 odom 표본의 나이가 넘어 쓰기 전에 중단되어 새 표본으로 재검사.

2026-12-23T22:11:02+09:00

cyclo_intelligence/docker/supervisor_api/{mission_localization.py,mission_navigation.py} — 촬영 시각 TF가 있는 최근 /scan 3개와 정적 지도 15cm 이내 일치율 중앙값 및 AMCL 공분산으로 출발 검사. 일반 최소 35%, 최대 XY 표준편차 0.30m·yaw 25도, 일치율 55% 미만은 0.25m·20도. 불량 시 주행 액션 없음·신선한 odom 0.7초 정지 조건에서만 /request_nomotion_update 1건씩 최대 12회. 복구는 55%·0.25m·20도 및 갱신된 추정과 비용지도, 로봇 칸 확인. 좌표 강제 지정·장애물 삭제 없음. 같은 경로의 canvas_run.py, autonomy_session.py, autonomy_runtime_operations.py와 cyclo_intelligence/orchestrator/orchestrator/bt/navigation/navigator.py — 최종 계획 실패(205/206/208 및 다중점 305/306/308)에만 불일치 복구 후 기존 Nav2 경로 검사로 1회 재시도. 정상 정합·취소·제어 실패·미수렴이면 재시도 금지.
검증 중 rclpy 내장 콜백 서명 오류를 lambda로 수정. 정지 재추정 7회 후 89%·0.37m·20.9도, 판정 보강 후 4회 추가로 90%·0.23m·10.8도. 실제 비용지도 4회 출발/목표 비용 0 및 연결 확인. 모의 단일 목표 재시도·반복 실패·정상 정합·제어 오류·중단 분기 확인. 실험 supervisor_api만 재시작, 22:10:30 ready=true, 추가 재추정 0건. 새 BT는 다음 실행 시 적용. 실험 Nav2·SG2 재시작, 미션 파일 변경, 실물 주행 없음. 장시간 주행 안정성·CPU 영향 및 실물 복구 주행 미검증.

## 변경 기록 · 2026-12-23 22:10 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev76 활용 목적. 기존 한 관찰 지점에 한 후보 목록만 있고 시야 간 전환마다 Nav2가 필요했던 부분을 보완했다. 경로는 cyclo_intelligence/ 기준. docker/supervisor_api/autonomy_config.py에서 head_views 두 개와 지점 후보 목록 연동, autonomy.py에서 시야별 시작 조건 확인, autonomy_session.py와 신규 autonomy_head.py에서 도착 자세 이후 머리 전용 JointControl 2초, 시야 전환 및 복귀 후 첫 시야 재개. SG2 head_joint2 pan ±0.35rad, head_joint1 tilt −0.2317~0.83rad. 새 /joint_states 두 축 오차 ≤0.01rad, 속도 ≤0.03rad/s를 0.2초 이상 확인하며 0.3초 초과 공백 시 다시 확인한다. reasoning.py에서 현재 시야 전환 뒤 카메라 헤더 시각과 수신 시각을 함께 검사한다. 기존 dwell_seconds를 시야별로 사용하며 시작 확인 중에는 연속 판정 완료 또는 중단까지 기다린다. 기본 3프레임. autonomy_runtime_control.py에서 기존 정지·재개 구현을 확인한 BaseMove와 WaitForFreshScan을 허용하고 이동 범위와 추론 정지 조건을 검사한다. 기존 Operate의 1222_mission 사전 검사 거부를 모의 환경에서 재현한 뒤 5개 지점 모두 통과했다.

2026-12-23T22:11:02+09:00

UI — orchestrator/ui/src/features/autonomyCanvas/components/RecordObservationEditor.js, OperateThoughtAction.js 및 hooks/useRecordMapEditSession.js. Record → Map & Mission → Edit observation route에 Scan two views in Operate 추가, 시야별 각도와 미션 및 공통 관찰 시간 저장, Operate에서 현재 시야 표시. 실험 Run, Operate, Qwen, bt_node 유휴 확인 후 robotis_1022_replica-cyclo의 supervisor_api만 재시작. 실험 nginx 및 orchestrator/ui/replica-build/의 index.html, asset-manifest.json, static/js/main.2f00a263.js, static/js/main.2f00a263.js.LICENSE.txt, static/js/771.9dafa029.chunk.js 반영. 17080 API 스키마와 HTML, manifest, 참조 파일 19개 바이트 일치 확인. 임시 이미지 실행 컨테이너와 빌드 폴더 정리.
검증 — docker/supervisor_api/test_autonomy_continuous.py, test_autonomy_runtime_pause.py, test_reasoning.py 및 위 UI 경로 components/RecordObservationEditor.test.js, hooks/useRecordObservationSpots.test.js에 회귀 검사 추가. ROS 포함 일괄 pytest는 테스트 통과 뒤 종료 오류가 있어 ROS 모의 검사 14건과 나머지 130건을 분리해 모두 정상 종료 확인. UI 76건 통과. 임시 지도 API 저장, 재조회, 이전 리비전 차단, Qwen 모의 요청별 후보 한 개, 시야 1 대기 → 시야 2 미션 → 복귀 → 시야 1, 실제 TreeLoader의 가상 노드 머리 단독 채널 검증. 실험 SG2 현재 정지 자세 수동 구독으로 안정 판정 및 이후 새 헤드 영상 3장 확인. 현재 지도와 1222_mission 수정 없음. 실제 좌우 운동, 실물 주행과 실제 Qwen 판정은 미시험. 1222_mission의 Start condition과 사용할 관찰 위치, 각도, 두 번째 미션은 사용자가 지정해야 한다.

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/autonomy_runtime_control.py

2026-12-23T22:05:57+09:00

내용 변경 관측 · SHA256 3d30210bcf2783db0c79be9d5a0a409522a5e543f3b2897fa1fcef6f846be96c

[수집 파일](updates/files/3d30210bcf2783db/cyclo_intelligence/docker/supervisor_api/autonomy_runtime_control.py)

## 변경 기록 · 2026-12-23 22:04 KST [페이퍼타월] — 1222_mission rev76 bin_1 반복 Navigation failed (status 6) 진단. 기준 Cyclo 1807190 / Worker 463b907. cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/{1c0ab17d-c847-4975-8892-062aebc3c372,932109ac-0540-47b1-94c6-15bf15a4b4ad,db577926-6daa-4218-b9de-f7ea71f495b4}.json, 실험 Worker /var/log/ai_worker_navigation/current 및 planner_server_59022, amcl_59018, ai_worker/ffw_navigation/{config/navigation.yaml,maps/room_yw_1208_crop.yaml}. 21:55:36 134×152 적용 정상. 첫 bin 구간 제어 취소 후 5회, 이어 두 번 각 7회 NavFn 경로 생성 실패. 정지 후 10개 전역 비용지도에서 출발·목표 모두 253, 출발점 정적 장애물 0.273m, 목표점 라이다 0.24m. 21:58:56.733 AMCL 표준편차 0.784/0.789m, yaw 0.893rad. 지도와 라이다 5개 독립 정합 시 추정 위치 차이 0.48~0.49m, 약 4도. 10cm 안 일치율 약 17%→89%, 반경 0.40m로 정적 지도+실측점 격자 연결성 5/5 복구(실주행 검증 아님). 위치 추정 불일치가 유력. 원본과 동일한 DifferentialMotionModel 및 0.35m/0.3rad 갱신 간격은 Omni 주행에서 검토 대상, 최초 이탈 원인은 미확정. 재위치 추정 및 신뢰도·정합 확인, Omni 모델 비교 권장. 진단만 수행, 설정·포즈·미션·서비스·실물 변경 없음.

2026-12-23T22:05:57+09:00



## Run 실패 · 1222_mission bin_1 db577926-6daa-4218-b9de-f7ea71f495b4

2026-12-23T22:00:54+09:00

bin_1: Navigation failed (action status 6)


[수집 파일](updates/files/891b0f88ec7e6217/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/db577926-6daa-4218-b9de-f7ea71f495b4.json)

## Run 실패 · 1222_mission papercore_1 da5c98f3-cc8c-49a5-8cd7-70c8514a8209

2026-12-23T22:00:54+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/1bfdd5433b607747/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/da5c98f3-cc8c-49a5-8cd7-70c8514a8209.json)

## Run 실패 · 1222_mission bin_1 932109ac-0540-47b1-94c6-15bf15a4b4ad

2026-12-23T22:00:54+09:00

bin_1: Navigation failed (action status 6)


[수집 파일](updates/files/08ac98c7b4485a37/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/932109ac-0540-47b1-94c6-15bf15a4b4ad.json)

## Run 실패 · 1222_mission bin_1 1c0ab17d-c847-4975-8892-062aebc3c372

2026-12-23T22:00:54+09:00

bin_1: Navigation failed (action status 6)


[수집 파일](updates/files/9cb31a2921cbcb19/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/1c0ab17d-c847-4975-8892-062aebc3c372.json)

## Run 실패 · 1222_mission papercore_1 1255fa1d-c651-4d97-a9f5-b78ead8ec10d

2026-12-23T22:00:54+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/215a5fa71c70e945/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/1255fa1d-c651-4d97-a9f5-b78ead8ec10d.json)

## 도킹 진단 · 20261223T125637.950329Z_target_papercore_c0a501

2026-12-23T22:00:54+09:00

Docking feedback unavailable: ViSP inconsistent with tabletop: 399 edge sites, 6.49px RMS
ViSP inconsistent with tabletop: 399 edge sites, 8.48px RMS
ViSP inconsistent with tabletop: 399 edge sites, 8.24px RMS
ViSP inconsistent with tabletop: 399 edge sites, 7.43px RMS
ViSP inconsistent with tabletop: 399 edge sites, 8.36px RMS
ViSP inconsistent with tabletop: 399 edge sites, 8.41px RMS
ViSP inconsistent with tabletop: 399 edge sites, 6.61px RMS
ViSP inconsistent with tabletop: 399 edge sites, 8.58px RMS
ViSP inconsistent with tabletop: 399 edge sites, 7.69px RMS
ViSP inconsistent with tabletop: 399 edge sites, 6.49px RMS

[수집 파일](updates/files/299dc095e015a9d1/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T125637.950329Z_target_papercore_c0a501/report.json)

## Run 상태 · 1222_mission · db577926-6daa-4218-b9de-f7ea71f495b4

2026-12-23T22:00:54+09:00

revision 76 · bin_1: Navigation failed (action status 6)

## 파일 변경 · runtime/update_replica.py

2026-12-23T21:55:50+09:00

내용 변경 관측 · SHA256 b5e832bf4752e12bd08ab2a428b5caa27d7fa5d50058174ad676becffe853653

[수집 파일](updates/files/b5e832bf4752e12b/runtime/update_replica.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/mission_navigation.py

2026-12-23T21:55:50+09:00

내용 변경 관측 · SHA256 0709c87a542a61d20353e258df18d8079838988a8759e71b4d96c66a7a1ea725

[수집 파일](updates/files/0709c87a542a61d2/cyclo_intelligence/docker/supervisor_api/mission_navigation.py)

## 파일 변경 · ai_worker/ffw_navigation/config/navigation.yaml

2026-12-23T21:55:50+09:00

내용 변경 관측 · SHA256 9451272f209be775071c2654bcea64a47a58368370b547d74b9041faf5549d39

[수집 파일](updates/files/9451272f209be775/ai_worker/ffw_navigation/config/navigation.yaml)

## 변경 기록 · 2026-12-23 21:55 KST [페이퍼타월] — 1222_mission rev76 Run 전 지도 미수신 복구. 기준 Cyclo 1807190 / AI Worker 463b907. cyclo_intelligence/docker/supervisor_api/{mission_navigation.py,navigation.py,app.py}에서 시작 검사에도 최신 TF·로봇 경계 적용, 상태 API에 last_route_check 추가. Run은 별도 단기 프로세스에서 읽기만 하고 단계별 오류 구별 및 제한 재조회. 기동 시 불일치 6초 지속 후 같은 지도 1회 재로드는 정지 odom·작업 및 주행 유휴·동일 출처 확인 조건. ai_worker/ffw_navigation/{src/replica_static_layer.cpp,replica_costmap.xml,CMakeLists.txt,package.xml,config/navigation.yaml}에서 기존 Nav2 StaticLayer 상속, 최초 지도 미수신에만 /map 구독 재생성 후 GetMap 최대 3회, 정상 수신 시 타이머 취소. state/navigation/{lib/libreplica_static_layer.so,share/ament_index/resource_index/nav2_costmap_2d__pluginlib__plugin/ffw_navigation}, runtime/update_replica.py, compose.private.json 으로 재생성 시 실험 전용 읽기 전용 연결, 현재 실험 Worker에도 설치. 기존 마운트 변경 없음.

2026-12-23T21:55:50+09:00

격리 Worker에서 초기 지도와 첫 GetMap 지도 누락 시 2번째 조회로 134×152 복구, 정상 시 조회 0건. 실제 기존 Nav2는 21:53:46 동일 지도 재로드로 134×152 복구, 검사 3회 성공. 실험 supervisor_api만 재시작 후 21:55:00 last_route_check.ready=true. 기존 SG2·Nav2 유지, 새 플러그인은 다음 Navigation 기동부터 사용. 실물 주행·미션 실행 없음. SHM OS 12 인과 미확정, 한도 변경 없음. 포트 확인 중 7100 상태 GET만 조회, 변경 작업은 실험 환경에 한함. 임시 시험 폴더 정리.

## 변경 기록 · 2026-12-23 21:46 KST [페이퍼타월] — 1222_mission rev76, Navigation not ready / Navigation startup changed or map server unavailable 원인 진단. 기준 Cyclo 1807190, AI Worker 463b907. 확인 경로 cyclo_intelligence/docker/supervisor_api/{mission_navigation.py,canvas_run.py,navigation.py}, 실험 Worker /var/log/ai_worker_navigation/current 및 /root/.ros/log/{planner_server,map_server,amcl}_*.log, Cyclo 로그. 21:40:12 d83ebd4e-35f6-4afc-bab2-0c32089a7bf2 papercore_1 ReturnToWaypoint status 6 당시에는 StaticLayer 134×152 적용. 전후 사전 검사 거절과 동일 원인으로 단정하지 않음. 21:41:16 Navigation 시작 후 room_yw_1208_crop 134×152 원점(-5.46,-2.428) 해상도 0.05m, 21:41:26 LoadMap 1회 및 AMCL 수신에도 planner_server 54317 StaticLayer no map received, 전역 비용지도 100×100 원점(0,0) 지속. 21:41:44/55, 21:42:15 Run HTTP 409, 새 Run 미생성. GetMap 요청은 서버 처리, 4초 공용 기한 중 응답 대기 세부 단계는 기록 부족. 별도 읽기 전용 ROS 문맥 5/5 지도 조회 10~21ms, TF (-2.693,0.575), 비용지도 불일치 5/5. /map 단일 발행자와 QoS 일치. Zenoh SHM OS error 12는 직전 지도 수신 성공 시에도 존재해 인과 미확정. 권장안은 기동 완료 조건에 실제 비용지도 동기화 포함, 유휴 시 제한된 수신측 복구 및 단계별 계측, 불일치 시 출발 금지 유지. 진단 기록만 추가. 배포·재시작·지도 변경·주행 없음.

2026-12-23T21:50:44+09:00



## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T21:40:34+09:00

내용 변경 관측 · SHA256 8a96995c6ce38cf3fb0e6116a26f7a6473b7c50663724fd5b813cee88b7f9bc7

[수집 파일](updates/files/8a96995c6ce38cf3/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml

2026-12-23T21:40:34+09:00

내용 변경 관측 · SHA256 9433becda459ce10c6f98cd0e72aee49dc08c0e93100d3825b63a86b20215e85

[수집 파일](updates/files/9433becda459ce10/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml)

## Run 실패 · 1222_mission papercore_1 d83ebd4e-35f6-4afc-bab2-0c32089a7bf2

2026-12-23T21:40:34+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/985cefe698b219e0/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/d83ebd4e-35f6-4afc-bab2-0c32089a7bf2.json)

## Run 실패 · 1222_mission  473373f9-ee94-42ea-9189-5ec60243712f

2026-12-23T21:40:34+09:00

SG2 startup check: /controller_manager/list_controllers response timed out (3 requests, 6.0s)


[수집 파일](updates/files/02d8af7b600e500e/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/473373f9-ee94-42ea-9189-5ec60243712f.json)

## Run 상태 · 1222_mission · d83ebd4e-35f6-4afc-bab2-0c32089a7bf2

2026-12-23T21:40:34+09:00

revision 76 · papercore_1: Waypoint task failed

## 파일 변경 · cyclo_intelligence/replica_table_dock/estimate.py

2026-12-23T21:35:24+09:00

내용 변경 관측 · SHA256 46dc362e66c6762b333425e56321bdd9bd21866da2402e75414e2606cfa22d9a

[수집 파일](updates/files/46dc362e66c6762b/cyclo_intelligence/replica_table_dock/estimate.py)

## Run 실패 · 1222_mission  6b584c85-e479-43e2-97aa-fb5b0a94787d

2026-12-23T21:35:24+09:00

SG2 startup check: /controller_manager/list_controllers response timed out (3 requests, 6.0s)


[수집 파일](updates/files/2c57586e8fc7b18f/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/6b584c85-e479-43e2-97aa-fb5b0a94787d.json)

## 변경 기록 · 2026-12-23 21:32 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. 1222_mission rev74 papercore_1, 실패 대응이 아닌 사용자 지정 위치 재교시. 현장 확인 후 제어권·정지 및 저장 자세 확인. 실험 SG2 양팔 7축씩만 FollowJointTrajectory로 6초간 1회 이동, 양쪽 SUCCEEDED. 실측 최대 관절 오차 좌 0.000012, 우 0.000062rad, odom 변화 0.032mm. 베이스·그리퍼·헤드·리프트 명령 없음. 이후 21:30:09.853 왼쪽 헤드 정류 영상, 정확 시각 TF, 관절·오도메트리와 검출 결과를 cyclo_intelligence/replica_table_dock/captures/papercore-goal-20261223-213009/{left.png,camera.json,waypoint_state.json,overlay.png}에 저장. map TF 미수신, 기존 시각 기준과 base_link TF 사용. 최초 snapshot은 Zenoh 경고 혼입으로 JSON 해석 실패, 동일 capture.py 출력에서 JSON만 분리해 저장.

2026-12-23T21:35:24+09:00

변경 — cyclo_intelligence/replica_table_dock/targets/papercore/goal.json 및 estimate.py의 planar_error에서 papercore에 한해 원래 목표 베이스 기준 +Y 0.05414m 적용. 사전 연속 16장 검출 16/16, 역변환 기준 좌측 이동량 53.916~54.400mm, 중앙값 54.144mm. 요청에 따라 전후 약 2.3mm와 방향 약 0.27도 차이는 보정하지 않음. README.md에 기준 분리와 재생법 기록. 기존 특징·영상·보정·모델, 도킹 워커·속도·XY 10mm·yaw 1도·영상/TF·LiDAR 안전 조건, Nav2 접근점과 미션 파일, 다른 도킹 타깃 유지. 동일 papercore 블록을 호출하는 모든 실험 미션에 적용.
검증 — 새 자세의 별도 20프레임과 해당 노출 시각 TF로 실제 실험 worker 검출·servo_velocity 무발행 계산 20/20 정지 판정, XY 최대 2.455mm, 횡방향 잔차 중앙값 +0.027mm, yaw 중앙값 -0.264도. TF callback 경고 1회 있었으나 사용 프레임 모두 정확 시각 TF 확인. 원본 기준 영상 재생 시 +54.14mm, 새 교시 영상 재생 시 전후 -2.09mm·좌우 -0.05mm. 5개 각도와 4개 타깃 수치 대조 및 실험 도킹·시간 제한·footprint·정류 회귀 테스트 36건 통과. 주행·실물 도킹·미션 재생·운영 수정 없음. 다음 BT 기동부터 적용.

## 변경 기록 · 2026-12-23 21:18 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. Inference 수동 준비 패널이 READY만 허용해 Stop 후 모델을 유지한 PAUSED에서 Clear를 강제하던 문제 수정. 경로는 cyclo_intelligence/orchestrator/ui/ 기준. src/hooks/useManualInferenceBlocker.js 추가, src/components/{InferencePosePanel,InferenceGripperPanel}.js 및 src/utils/{inferencePoseControl,gripperControl}.js에서 PAUSED 수동 조작 허용 및 안내 변경. PAUSED 패널을 볼 때만 canvas-run/status와 autonomy/status를 확인하고 미션 소유·상태 확인 실패 시 잠금. src/pages/InferencePage.js와 src/components/InferenceControlPanel.js에서 Start/Resume 요청 대기와 수동 조작 간 상호 잠금. 기존 녹화·로딩·동기화·추론 중 잠금, 로봇 관절 한계·제어기·경합 검사는 유지. 서버/모델/미션 설정 변경 없음.

2026-12-23T21:20:04+09:00

검증 — src/components/{InferencePosePanel,InferenceGripperPanel,InferenceControlPanel}.test.js에 Stop 후 허용, Run/Operate 잠금, 통신 복구 및 재개 경합 회귀 검사. 관련 8개 스위트 129건 통과. 읽기 전용 의존성의 ESLint 캐시 생성 실패로 캐시 없는 별도 검사 수행(오류 0, 기존 훅 의존성 경고 2건), 실험 이미지로 빌드 성공. 미션 유휴 확인 후 replica-build/{asset-manifest.json,index.html,static/js/main.56176073.js,static/js/main.56176073.js.LICENSE.txt} 및 실험 Cyclo nginx에 반영. 17080 HTTP 자산·manifest 20건 일치. 임시 빌드와 검사 컨테이너 정리. 서비스 재시작·실물 명령 및 운영 변경 없음. 기존 브라우저 탭은 새로고침 필요.

## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js

2026-12-23T21:14:57+09:00

내용 변경 관측 · SHA256 7b86d616dffc797ad7e5a476c02903b70ce9285b8a863bc1ba30c285d1d1a10e

[수집 파일](updates/files/7b86d616dffc797a/cyclo_intelligence/orchestrator/ui/src/utils/inferencePoseControl.js)

## 파일 변경 · cyclo_intelligence/orchestrator/ui/src/utils/gripperControl.js

2026-12-23T21:14:57+09:00

내용 변경 관측 · SHA256 014d88ec43887c2fb143b594d4c1d30a1e2e8b6191845e7670d869689876f4fc

[수집 파일](updates/files/014d88ec43887c2f/cyclo_intelligence/orchestrator/ui/src/utils/gripperControl.js)

## 변경 기록 · 2026-12-23 21:07 KST [페이퍼타월] — 실험 Cyclo 복제 1807190 / GR00T 오버레이 51d4c89. Inference 탭에 RobotisSW/holder5-groot-n17 리비전 bde6b3b2fd53839ee5b8f678ba1626b9563c57b3의 holder5_action_3cam_latest_vlm/checkpoint-16000 추가. /mnt/ssd/robotis-main-lab-models/holder5-groot-n17/checkpoint-16000에 원본 config.json, processor_config.json, embodiment_id.json, statistics.json, model.safetensors.index.json, model-00001~00003-of-00003.safetensors 총 8개 12,580,637,040바이트만 저장. 학습 재개·실험 로그 파일 제외. HF 해시 전부 일치, safetensors 헤더 1,030개 항목과 인덱스 일치. runtime/groot_best.py, compose.private.json에 실험 GR00T 전용 /workspace/model/groot/holder5-groot-n17/checkpoint-16000 읽기 전용 bind 추가. lerobot_source/docker/workspace/model/groot/holder5-groot-n17/checkpoint-16000/에는 UI 탐색용 config.json과 processor_config.json 원본 사본만 배치.

2026-12-23T21:09:54+09:00

검증 및 적용 — 사용자 Stop·Clear 후 실험 GR00T 종료 및 미션 유휴 확인. 기존 실험 이미지 53cf740f6468, 네트워크 격리 임시 컨테이너에서 native 로더와 합성 카메라 3개 및 양팔 통계 입력으로 Orin GPU 추론 성공. letter_box_transform=False, 양팔 각각 (1,24,8) 유한 출력, 임시 컨테이너 자동 삭제 확인. ./lab check 통과. 실험 GR00T만 재생성해 중지 상태 유지, 기존 마운트 유지 및 신규 읽기 전용 연결 1개 확인. 실험용 UI 제어 브로커 갱신 후 상태 API의 신규 ID 일치, /browse_file에서 checkpoint-16000 선택 가능 확인, inference/options 기본·최대 chunk 24. Cyclo·SG2·router·worker ID와 시작 시각 동일. 실물 명령 및 미션 변경·운영 변경 없음.

## 파일 변경 · runtime/groot_best.py

2026-12-23T21:04:45+09:00

내용 변경 관측 · SHA256 456114f956f947dfce41bde58d09268c0a5a1f199ca200f2967973395fd71973

[수집 파일](updates/files/456114f956f947df/runtime/groot_best.py)

## 파일 변경 · cyclo_intelligence/orchestrator/tests/bt/test_joint_control_targets.py

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 d1ca81a2afbcc620fb725b1b74ea854cbaa1045b7785743f8ff2ae73a25c8a06

[수집 파일](updates/files/d1ca81a2afbcc620/cyclo_intelligence/orchestrator/tests/bt/test_joint_control_targets.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 7ef8436798b8761fb1da5ef7aa418020c7a2ba8f387ab9460b85682f4eefad0b

[수집 파일](updates/files/7ef8436798b8761f/cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 dc08e6ec4840b45113b9c8ea4ef57ebf16fd2306c64d63d0609b3d4cab132edd

[수집 파일](updates/files/dc08e6ec4840b451/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 5eaf94e16cc70c0a0c3f0e1dd86bcfedbcefe55f83e86011c6e5fde672390021

[수집 파일](updates/files/5eaf94e16cc70c0a/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 6b3f812681b1c0091ea934227dc712aebf50cbeccb77df0c0694c54ab1de8463

[수집 파일](updates/files/6b3f812681b1c009/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_3_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 567a0468ccb4a6a9e098651d9e9e67571e960975444c25057af49b8419a695cb

[수집 파일](updates/files/567a0468ccb4a6a9/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml

2026-12-23T20:54:34+09:00

내용 변경 관측 · SHA256 055ad73bef541f77cebf710124c6ba2a683780012a764414d631f06b397a5a63

[수집 파일](updates/files/055ad73bef541f77/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_1_2/main.xml)

## 변경 기록 · 2026-12-23 20:51 KST [페이퍼타월] — 실험 Cyclo 1807190 / Worker 463b907. 1222_mission rev70 → 74, Run 76aec482-100a-4cf8-8b71-ba538dad27ab papertowel_1/Papertowel_prepose에서 롤 파지 중 오른쪽 그리퍼 잔차 0.21767rad로 추론 전 중단. 요청 범위를 미션 전체 JointControl로 확대. 경로는 cyclo_intelligence/ 기준. orchestrator/orchestrator/bt/actions/joint_control.py에서 command_only_gripper를 단일 이름과 쉼표로 구분한 복수 이름 모두 허용하도록 변경. 개별 채널 및 동시 팔 목표 유효성 확인 유지. 실험 저장 API로 docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/{waypoint_1_2,waypoint_2,waypoint_3_2,waypoint_4}/main.xml 4개에 그리퍼 명령이 있는 모든 JointControl의 좌우 해당 관절을 명시. Papercore_gripper_close 기존 접촉 설정 제거. Basket_gripper_close의 기존 단일 지정 유지. 13개 중 12개에 그리퍼 명령(양손 8, 한 손 4), 나머지 docking_pose는 그리퍼 명령 없음. 2초 궤적, 자세, 나머지 관절 판정, 정지·일시정지, ArmStateGate 유지. 파지·놓기 실패 시에도 그리퍼 자체로는 중단되지 않음.

2026-12-23T20:54:34+09:00

검증 — orchestrator/tests/bt/test_joint_control_targets.py에 양손 모의 검사 추가. 대상 및 test_pause_resume.py 합계 31건 통과. 저장 전후 설치 TreeLoader로 13개 블록 모의 발행, 그리퍼 20개 목표의 피드백 누락·오차·NaN 무시, 나머지 185개 목표 개별 오차·누락 거부. 실험 API 재조회 및 XML 7개 대조 완료, 명령 대상·값·시간, 리비전 외 manifest 동일. 다음 Run부터 적용. 실물 동작·서비스 재시작·다른 미션·운영 변경 없음.

## Run 실패 · 1222_mission papercore_1 a9a0de5f-eef7-4020-98eb-018110a942fa

2026-12-23T20:49:24+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/48f79bf83afb8a4b/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/a9a0de5f-eef7-4020-98eb-018110a942fa.json)

## Run 실패 · 1222_mission papertowel_1 76aec482-100a-4cf8-8b71-ba538dad27ab

2026-12-23T20:49:24+09:00

papertowel_1: Waypoint task failed


[수집 파일](updates/files/3771765022cb8f84/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/76aec482-100a-4cf8-8b71-ba538dad27ab.json)

## Run 실패 · 1222_mission papertowel_1 5c289ccd-20ae-491b-aed0-f88d680c0998

2026-12-23T20:49:24+09:00

papertowel_1: Waypoint task failed


[수집 파일](updates/files/195d666c4275d801/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/5c289ccd-20ae-491b-aed0-f88d680c0998.json)

## Run 상태 · 1222_mission · 76aec482-100a-4cf8-8b71-ba538dad27ab

2026-12-23T20:49:24+09:00

revision 70 · papertowel_1: Waypoint task failed

## 변경 기록 · 2026-12-23 20:49 KST [페이퍼타월] — 실험 Cyclo 1807190 / Worker 463b907. 1222_mission rev70 Run 76aec482-100a-4cf8-8b71-ba538dad27ab papertowel_1 단독 실행에서 추론 미시작. /api/canvas-run/status, 실험 Cyclo·GR00T·SG2 로그, /var/log/bt_node/current, cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/{waypoint_2,waypoint_4}/main.xml 및 cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py 대조. catalog 1차 지연은 2차 복구. 20:45:11 PaperTowelHolder checkpoint-16000 로드 시작, TravelWithTask와 도킹 성공. 20:45:45.284 Papertowel_prepose → 20:46:08.248 우측 gripper_r_joint1만 0.78233/1.0rad, age 10ms, 오차 0.21767 > 0.05로 시간 초과. Papertowel_Resume 미실행. 20:48:39 오른손 영상에서 롤 파지, 별도 50표본 0.78080~0.78233rad, effort 660~661. Basket_gripper_close에만 적용된 command_only_gripper를 Papertowel_prepose에도 선택 적용하거나 파지 유지용으로 기존 관절 명령에서 제외하는 방안 검토. Endpose도 같은 목표로 추후 별도 검토. 진단 기록 외 변경·실물 동작·재기동 없음.

2026-12-23T20:49:24+09:00



## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T20:44:14+09:00

내용 변경 관측 · SHA256 4a1bd2a66f2de53832f1f8f2bd981babfc2cd788edfea94c1aeff676a1a24d53

[수집 파일](updates/files/4a1bd2a66f2de538/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml

2026-12-23T20:44:14+09:00

내용 변경 관측 · SHA256 23b77b935ab86521c33a3ddffc6334285de247afeafe91e10b301c84cf870eab

[수집 파일](updates/files/23b77b935ab86521/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T20:39:04+09:00

내용 변경 관측 · SHA256 1ebf38fa716c9a39ebfb325f592367b96c2a61a5b63d5858db781e7eac4a0fbe

[수집 파일](updates/files/1ebf38fa716c9a39/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml

2026-12-23T20:39:04+09:00

내용 변경 관측 · SHA256 0f4481452b3e0c018306e9d12913f51d14e05c1d149c4b7531e8345f1b690e59

[수집 파일](updates/files/0f4481452b3e0c01/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_2/main.xml)

## Run 실패 · 1222_mission papertowel_1 c1594310-acf0-48d2-bc1b-291b60539e72

2026-12-23T20:39:04+09:00

papertowel_1: Waypoint task failed


[수집 파일](updates/files/f919db734dc9266a/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/c1594310-acf0-48d2-bc1b-291b60539e72.json)

## 파일 변경 · cyclo_intelligence/orchestrator/tests/bt/test_joint_control_targets.py

2026-12-23T20:33:54+09:00

내용 변경 관측 · SHA256 a1218871af8612644114bee69f98b4f3b5a9f8921692e15943c99a9d087f3a13

[수집 파일](updates/files/a1218871af861264/cyclo_intelligence/orchestrator/tests/bt/test_joint_control_targets.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py

2026-12-23T20:33:54+09:00

내용 변경 관측 · SHA256 6c144504cc0effe1d0e5fecdde724848af4ed1c1657e0b227fa5526beeaefcde

[수집 파일](updates/files/6c144504cc0effe1/cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T20:33:54+09:00

내용 변경 관측 · SHA256 e312a83efbe31a92991fdb443be796fa5178231ef80c266d57eae7e57a41c672

[수집 파일](updates/files/e312a83efbe31a92/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml

2026-12-23T20:33:54+09:00

내용 변경 관측 · SHA256 af5d0c372a56b92c263f66f0c245a5b2b531022eabade61835d8b460c81e2d0e

[수집 파일](updates/files/af5d0c372a56b92c/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml)

## Run 실패 · 1222_mission papercore_1 f1e88458-0343-48be-b2d1-a3e907487e9d

2026-12-23T20:33:54+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/4b1374b679949b20/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/f1e88458-0343-48be-b2d1-a3e907487e9d.json)

## Run 상태 · 1222_mission · f1e88458-0343-48be-b2d1-a3e907487e9d

2026-12-23T20:33:54+09:00

revision 67 · papercore_1: Waypoint task failed

## 변경 기록 · 2026-12-23 20:32 KST [페이퍼타월] — 실험 Cyclo feature-demo-prep 1807190 / Worker 463b907. Run 08951266-a875-4ef7-9c00-541afb158c22의 basket_1에서 실제 롤 파지 후 잔차 0.24835rad가 접촉 허용 0.20rad를 넘어 타임아웃. 요청대로 1222_mission rev66 → 67의 Basket_gripper_close에 한해 그리퍼 완료 판정 제거. 경로는 cyclo_intelligence/ 기준. orchestrator/orchestrator/bt/actions/joint_control.py에 command_only_gripper 선택 속성 추가. 지정한 그리퍼의 명령은 발행하고 도달·접촉·피드백 유무 검사 및 미도달 목록에서만 제외. 기존 궤적 시간 및 나머지 팔 관절의 도달·최신성 검사 유지. 일시정지·정지용 hold 검사는 유지. docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml에서 해당 블록 접촉 속성 3개를 command_only_gripper="gripper_r_joint1"로 교체. 닫기 1.0, 2초 유지. 실험 저장 API로 반영, 나머지 XML 6개 해시 및 revision 외 manifest 동일.

2026-12-23T20:33:54+09:00

검증 — orchestrator/tests/bt/test_joint_control_targets.py 회귀 검사 추가, 대상 18개 및 orchestrator/tests/bt/test_pause_resume.py 12개 통과. 저장 후 실험 설치 TreeLoader로 실제 XML을 모의 발행기에 연결해 8개 명령 및 2초 유지, 그리퍼 0.75165·0·NaN·누락 시 팔 정상이라면 통과, 7개 팔 관절 각각 오차·누락 시 거부 확인. 다음 Run용으로 반영. 파지 실패도 그리퍼 피드백으로 차단하지 않음. 실물 동작·재시작·운영 변경 없음.

## 변경 기록 · 2026-12-23 20:30 KST [페이퍼타월] — 실험 Cyclo 1807190 / Worker 463b907, 1222_mission rev66, Run 08951266-a875-4ef7-9c00-541afb158c22. basket_1 실패 진단. /api/canvas-run/status, 실험 Cyclo /var/log/bt_node/current와 SG2 로그, cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml 및 cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py 대조. 준비 조회 6종 첫 시도 통과. 주행·LiDAR 도킹·추론 종료 자세·Basket_Stop 성공. 20:26:32.159 SG2 우측 그리퍼 명령 제한 로그에서 이미 실측 0.751651, effort 661. Basket_gripper_close 20:26:32.463 시작, 20:26:49.638 타임아웃. 우측 그리퍼 0.75165 / 목표 1.0, 오차 0.24835rad로 위치 0.05 및 접촉 0.20 초과, 속도 0, effort 661, age 0.000s. 실패 후 20:29 헤드·오른손 영상에서 롤 파지 확인. 별도 약 3.4초 /joint_states 341건 위치 0.75165~0.75318, effort 660~661. 모든 표본 기준 0.20 통과 0건, 가상 0.25/0.30에서 속도 절대값 0.03 이하 등 연속 유지 최장 0.139초(조건 0.25초). 실제 실행기 표본 주기와 다르고 당시 전체 궤적은 미확인. Basket 전용 파지 위치 구간·위치 안정성·부하 지속 복합 판정 검토 권장. 진단 기록 외 코드·설정·미션·운영 변경과 로봇 조작 및 재실행 없음.

2026-12-23T20:33:54+09:00



## Run 실패 · 1222_mission basket_1 08951266-a875-4ef7-9c00-541afb158c22

2026-12-23T20:28:44+09:00

basket_1: Waypoint task failed


[수집 파일](updates/files/19f38a064ae7ac9f/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/08951266-a875-4ef7-9c00-541afb158c22.json)

## Run 상태 · 1222_mission · 08951266-a875-4ef7-9c00-541afb158c22

2026-12-23T20:28:44+09:00

revision 66 · basket_1: Waypoint task failed

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/bt_node.py

2026-12-23T20:23:34+09:00

내용 변경 관측 · SHA256 adfc035906e8301daffc3128fe0e1f2cf2de8efaab5a5a2620aed13b63180683

[수집 파일](updates/files/adfc035906e8301d/cyclo_intelligence/orchestrator/orchestrator/bt/bt_node.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/sg2_drive_admission.py

2026-12-23T20:23:34+09:00

내용 변경 관측 · SHA256 f0ca8a5c104fd47dcdb9a1214c38b46bfdf98c88bae07f07e0fefe03dfab344b

[수집 파일](updates/files/f0ca8a5c104fd47d/cyclo_intelligence/docker/supervisor_api/sg2_drive_admission.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_runtime.py

2026-12-23T20:23:34+09:00

내용 변경 관측 · SHA256 91b86fec6759d78a0e5c2dd5f097f2d80111eafbd9bb55e1e9f2d7e2e6e0bf4b

[수집 파일](updates/files/91b86fec6759d78a/cyclo_intelligence/docker/supervisor_api/canvas_runtime.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_run.py

2026-12-23T20:23:34+09:00

내용 변경 관측 · SHA256 75d70e07364771e95db802aec1a158f7240f277629a0579fabd9a8e8d71d72dd

[수집 파일](updates/files/75d70e07364771e9/cyclo_intelligence/docker/supervisor_api/canvas_run.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/autonomy_runtime.py

2026-12-23T20:23:34+09:00

내용 변경 관측 · SHA256 f056350db936cff06bf21f135d67b66c240f6a27bbddfbf1ea76c0078e0fc7bd

[수집 파일](updates/files/f056350db936cff0/cyclo_intelligence/docker/supervisor_api/autonomy_runtime.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/autonomy_arrival.py

2026-12-23T20:23:34+09:00

내용 변경 관측 · SHA256 cd93303a520691ac994ad18187e0fbbd95e5434c7f71a7778c86841f4afc1424

[수집 파일](updates/files/cd93303a520691ac/cyclo_intelligence/docker/supervisor_api/autonomy_arrival.py)

## 변경 기록 · 2026-12-23 20:23 KST [페이퍼타월] — 1222_mission rev66, Run ed03d1c1-47d3-415c-b099-89e6d77ec4b9 / 90cbad45 / 3391313e 준비 중 ROS response timed out, 69923b6e / 3b33c17f 컨트롤러 조회 미응답 대응. 복제 Cyclo feature-demo-prep 1807190, Worker 463b907. ROBOTIS-GIT/cyclo_intelligence GitHub main의 orchestrator/ui/src/features/missionCanvas/hooks/useMissionBtNodeLease.js blob 0f2b8f8434c28f6e53d7a9b11c2259e49a021607과 실험 저장소 origin/main 9d6fa54 동일. 공식 브라우저 방식은 up 및 catalog를 최대 10회 확인(요청 1초, 반복 사이 500ms), 복제 원본 mapWorkspace 버전은 BT readiness 서비스 발견도 확인. 기존 1022 서버 Run은 카탈로그 5초 1회. 브라우저 의존성 복원 없이 서버에서 준비 확인과 읽기 요청만 보강.

2026-12-23T20:23:34+09:00

변경 경로는 cyclo_intelligence/ 기준. docker/supervisor_api/canvas_readiness.py 추가 — 시작 조회 6개 허용 목록, 시계 각 8초·컨트롤러/파라미터 각 6초·catalog 10초 내 최대 3회. 취소·응답 만료 시 미결 요청 해제, 늦은 응답 분리, 명시적 거부와 잘못된 값은 재시도하지 않음. docker/supervisor_api/{canvas_run.py,canvas_runtime.py,autonomy_runtime.py,autonomy_arrival.py,sg2_drive_admission.py} — Run ID 전달, executor 동작 및 시간, 엔진 시작 이후 2.5초 이내 새 유휴 heartbeat와 제어 서비스 15초 내 확인, catalog 응답 후 재확인. canvas_probe에 요청·응답 시각, 시도 횟수·소요시간·spin 간격 기록. orchestrator/orchestrator/bt/bt_node.py — catalog_probe 서버 수신 및 반환 준비 시각 기록. 실행·주행·추론 요청 재전송 규칙 불변. 세션 상시 공유는 시작 지연 원인으로 확인되지 않아 보류.
검증 — 저장소 루트에서 Supervisor 관련 102건 통과. 별도 ROS 이름에서 첫 응답 3.9초 지연 및 실패 응답을 주입, 해당 응답 폐기 및 두 번째 실제 카탈로그 응답으로 4.32초 내 준비 통과. 3회 무응답 6.00초 내 차단, 3번째 복구·Stop 취소·유휴 상태 만료·실행 중·명시적 거부·동작 서비스 거부 시험 통과. 실제 SG2 시계/컨트롤러/설정 읽기 통과. 20:22 유휴 상태 확인 후 실험 Cyclo supervisor_api만 PID 73→21606 재시작. 이전 프로세스 종료 중 ui_preview.py:113에서 이미 종료된 ROS context 정리 오류 발생. 새 API 정상 기동 및 UI·양 손목·ZED 미리보기 HTTP 200 JPEG 수신, Canvas idle, Nav2 기존 PID 유지. 실험 컨테이너·SG2·운영 환경 재시작이나 실물 명령 없음. 임시 시험은 메모리에서 실행, 실제 미션 주행 검증과 원래 간헐 누락 구간 확정은 남음.

## 변경 기록 · 2026-12-23 20:14 KST [페이퍼타월] — 실험 Cyclo 1807190 / Worker 463b907, 1222_mission rev66. docker/workspace/navigation/.papertowel_run_issues (cyclo_intelligence 하위) 및 실험 /var/log/bt_node/current와 API 시간 대조. ed03d1c1-47d3-415c-b099-89e6d77ec4b9에서 20:09:44.390 시작 요청 수락, 20:09:50.161 BT 실행기 대기, 트리 로드 없이 20:09:55.033 종료, 세 waypoint pending. 90cbad45 및 3391313e도 BT 준비 직후 약 5초 뒤 종료. cyclo_intelligence/docker/supervisor_api/{canvas_run.py,canvas_runtime.py,autonomy_runtime_control.py,sg2_drive_admission.py,autonomy_arrival.py} 대조 결과 이번 실패는 /bt/nodes/catalog 5초 단일 응답 대기 단계. 69923b6e와 3b33c17f는 BT 이전 /controller_manager/list_controllers 3초 미응답. 신규 연결 초기화·응답 전달·executor 처리 중 지연 지점은 요청별 기록 부재로 미확정. 사후 SG2 9개 active, 읽기 전용 컨트롤러 12회 2.0~5.8ms, 시계 12회 성공. 별도 이름의 진단용 GetNodeCatalog에서 동일 레지스트리 생성·전송 22/22 정상(동일 프로세스 12회, 프로세스 분리와 TF 구독 10회), 최대 50.2ms. 진단 노드 종료. 권장 — 준비 상태 heartbeat 및 응답 확인, 전체 기한 내 읽기 전용 요청만 재시도, 서비스별 송수신·executor 시각 기록, 실행 명령 자동 재전송 금지. 진단 기록 외 변경, 재시작, 실물 명령 없음.

2026-12-23T20:18:26+09:00



## Run 실패 · 1222_mission  ed03d1c1-47d3-415c-b099-89e6d77ec4b9

2026-12-23T20:13:21+09:00

ROS response timed out


[수집 파일](updates/files/8f9263941d867343/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/ed03d1c1-47d3-415c-b099-89e6d77ec4b9.json)

## Run 실패 · 1222_mission  90cbad45-f0bb-4b6e-a6fb-abb85e3522a0

2026-12-23T20:13:21+09:00

ROS response timed out


[수집 파일](updates/files/ca396369660a5174/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/90cbad45-f0bb-4b6e-a6fb-abb85e3522a0.json)

## Run 실패 · 1222_mission  69923b6e-3709-4ea2-a889-56be97ab4bb8

2026-12-23T20:13:21+09:00

/controller_manager/list_controllers did not respond. Restart the experimental SG2 with ./lab robot-stop and ./lab robot-start.


[수집 파일](updates/files/303dafd3b145d007/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/69923b6e-3709-4ea2-a889-56be97ab4bb8.json)

## Run 상태 · 1222_mission · ed03d1c1-47d3-415c-b099-89e6d77ec4b9

2026-12-23T20:13:21+09:00

revision 66 · ROS response timed out

## 파일 변경 · ai_worker/ffw_bringup/ffw_bringup/follower_initializer.py

2026-12-23T20:03:04+09:00

내용 변경 관측 · SHA256 daafc8e31ce2b558ac72718e2a000dbc517eeb3235b4d3ae4c252bfd41d344c9

[수집 파일](updates/files/daafc8e31ce2b558/ai_worker/ffw_bringup/ffw_bringup/follower_initializer.py)

## 변경 기록 · 2026-12-23 19:58 KST [페이퍼타월] — 실험 Cyclo 1807190 / Worker 463b907. 1222_mission Run 3b33c17f-5847-4c55-9ac5-63020a13ccd2는 controller_manager/list_controllers 무응답으로 papertowel_approach·papertowel_1 모두 pending. 이 무응답의 최초 원인은 미확정. 이후 실험 SG2 2ead805688d0 재기동은 ai_worker/ffw_bringup/ffw_bringup/follower_initializer.py의 /cmd_vel 선등록 검사에서 중단됨. runtime/hardware.py stop 이후에도 실험 Worker의 collision_monitor와 docking_server가 발행자로 남음. SG2 종료·Nav2 액션 종료·Canvas owned=false/control=idle·Autonomy idle·bt_node down 확인 후 실험 17080 /api/navigation/stop 정상 종료. 실험 Worker에서 SG2 설정 그대로 check_command_topics 2초 통과, ./lab robot-check 통과. 시간 동기화 정상, UDP 2368/2369 점유 없음. 기록 한도 4 GiB는 별도, 로그 보존. 실험 UI·Worker 유지, 코드나 기동 보호 설정 변경, 운영 환경 조작 또는 실물 재기동 없음. 현장 SG2 기동 후 Navigation 및 위치 확인 필요.

2026-12-23T20:03:04+09:00



## Run 실패 · 1222_mission  3b33c17f-5847-4c55-9ac5-63020a13ccd2

2026-12-23T19:57:58+09:00

/controller_manager/list_controllers did not respond. Restart the experimental SG2 with ./lab robot-stop and ./lab robot-start.


[수집 파일](updates/files/0b4b5760a07e558f/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/3b33c17f-5847-4c55-9ac5-63020a13ccd2.json)

## Run 상태 · 1222_mission · 3b33c17f-5847-4c55-9ac5-63020a13ccd2

2026-12-23T19:57:58+09:00

revision 66 · /controller_manager/list_controllers did not respond. Restart the experimental SG2 with ./lab robot-stop and ./lab robot-start.

## 파일 변경 · cyclo_intelligence/replica_table_dock/papertowel.py

2026-12-23T19:06:24+09:00

내용 변경 관측 · SHA256 80306fd500032aa730fb56ec70d1b139822693de1df9ae5fa6a3a4270ca92561

[수집 파일](updates/files/80306fd500032aa7/cyclo_intelligence/replica_table_dock/papertowel.py)

## 파일 변경 · cyclo_intelligence/replica_table_dock/estimate.py

2026-12-23T19:06:24+09:00

내용 변경 관측 · SHA256 713902be6bc48228c4af093da37da4b3321fe67a4ac7157ec7f6d0fd5b916d2f

[수집 파일](updates/files/713902be6bc48228/cyclo_intelligence/replica_table_dock/estimate.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py

2026-12-23T19:06:24+09:00

내용 변경 관측 · SHA256 3fd4ac918f6d3e773321ae9614a618d926a13c3f9c496138f6819c81323dc39d

[수집 파일](updates/files/3fd4ac918f6d3e77/cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py)

## 변경 기록 · 2026-12-23 19:06 KST [페이퍼타월] — Cyclo 1807190 / Worker 463b907 실험 복제. 1222_mission rev66 papertowel_1, Run 07e31b46-24a4-4bfc-b186-4f0eb570cad3의 약 49cm 원거리 초기 검출 실패 대응. 모든 실험 papertowel 블록에 적용. cyclo_intelligence/replica_table_dock/targets/papertowel/{approach.png,approach.json}에 정지 좌우 영상으로 정합한 상판 일부와 보정 정보 추가. 앞 모서리·받침·축의 양안 재투영으로 기존 모델에 정합, 6쌍 받침 추정 RMS 1.57~1.61mm. 같은 디렉터리의 기존 최종 교시 자료 보존. cyclo_intelligence/replica_table_dock/{estimate.py,papertowel.py,README.md} 및 cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py 변경. 근거리 우선, 무늬 부족 시 원거리 상판 SIFT를 기존 모델 좌표로 변환. 동일 15점·분포·PnP·ViSP·상판 세 변·받침 세 호·노출 축 양쪽 검증. 정지 탐색 800ms, 이동용 새 영상 500ms와 촬영 TF, 오도메트리 기준 목표 변화 55mm/4° 제한. 전방 (15,58]cm·횡 14cm·yaw 10° 이내에서 시각 피드백으로 0.035m/s 이하 접근, 기존 LiDAR 검사와 3초 차체 예측 검사 병행. 35cm 안 근거리 기준 0.5초 내 2회 후 정밀 제어로 고정. 근거리 상실 시 정지, 시간 초과 시 실패. 기존 10mm·1°·0.05m/s 및 0.7초/5회 유지. Nav2 좌표·지도·미션·Basket LiDAR·운영 환경 변경 없음.

2026-12-23T19:06:24+09:00

무이동 검증 — 실험 Cyclo 실제 import 경로 및 bt_node 유휴 확인. 교시 후 별도 정지 영상 6/6 성공, 22~29점, 전방 485.5~489.0mm·우측 51.7~52.1mm, 첫 검출 234ms·추적 68~98ms. 기록된 원/근거리 영상을 각각 투영한 50~2cm 모의 구간에서 30cm에 기준 영상 변경, 정지 확인 명령 후 두 번째 근거리 관측으로 인계, 원래 교시와 별도 근거리 영상에서 정밀 오차 기준 통과. 단일 원본을 전체 거리로 합성하면 일부 검출 실패. 합성 인계는 실제 연속 주행 검증을 대체하지 않음. 인공 장애물·오도메트리 불일치·빈 영상·심 있는 홀더·근거리 상실 거부, 단계 경계 검사 및 기존 도킹 테스트 62건 통과. 정적 room_yw_1208_crop 지도와 현재 접근 궤적이 겹침, 동일 정지 위치 실측 113회 차체 계측상 차단 0회. 지도 차이 원인 미확정, 실주행 전 현장 통로·팔·롤 여유 확인 필요. 실험 마운트로 다음 BT 실행 시 자동 반영. 제어 명령 발행·실물 주행·재기동 없음. 임시 영상과 시험 파일 제거.

## 변경 기록 · 2026-12-23 18:54 KST [페이퍼타월] — Cyclo 1807190 / Worker 463b907, 1222_mission rev66 Run 07e31b46-24a4-4bfc-b186-4f0eb570cad3 papertowel_1 초기 매칭 실패 후 시각 접근 타당성 확인. cyclo_intelligence/replica_table_dock/{estimate.py,registration.py,targets/papercore,targets/papertowel}, cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py 비교. 공통 정밀 도킹, 상판 마스크와 정지 초기 탐색 경로 차이. 실패 후 정지 위치에서 첫 프레임의 홀더 제외 상판을 임시 원거리 기준으로 사용. 별도 5프레임에 배율 .625, RANSAC 1.25px로 측정한 기하 일치점은 기존 papertowel 4~6개, papercore 7~11개, 원거리 후보 34~38개(기준 15). 평면 투영으로 전진 10~25cm 변화를 합성한 경우 후보 25~32개. 동일 정지 시점의 매칭 진단으로 실측 주행·자세 정확도·인계 성공 미검증. 원거리 기준을 기존 교시 좌표에 정합하고 근거리 검증 후 인계하는 방안 제안. 기록 외 채택·코드 변경·참조 저장·배포·실물 명령 없음.

2026-12-23T18:56:04+09:00



## Run 실패 · 1222_mission papertowel_1 07e31b46-24a4-4bfc-b186-4f0eb570cad3

2026-12-23T18:45:48+09:00

papertowel_1: Waypoint task failed


[수집 파일](updates/files/690dff0178abf4ea/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/07e31b46-24a4-4bfc-b186-4f0eb570cad3.json)

## 도킹 진단 · 20261223T094123.684347Z_target_papertowel_58fd52

2026-12-23T18:45:48+09:00

Docking feedback unavailable: Insufficient tabletop texture matches


[수집 파일](updates/files/e48ca628e9f2edd1/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T094123.684347Z_target_papertowel_58fd52/report.json)

## Run 상태 · 1222_mission · 07e31b46-24a4-4bfc-b186-4f0eb570cad3

2026-12-23T18:45:48+09:00

revision 66 · papertowel_1: Waypoint task failed

## 변경 기록 · 2026-12-23 18:45 KST [페이퍼타월] — Cyclo 1807190 / Worker 463b907 실험 복제, 1222_mission rev66 Run 07e31b46-24a4-4bfc-b186-4f0eb570cad3. papertowel_approach → papertowel_1 두 지점만 선택. 실험 Worker bt_navigator 및 controller_server 로그에서 18:40:54 중간점 성공, 실험 Cyclo /var/log/bt_node/current에서 18:40:55 재관측 성공, 18:40:58~18:41:09 최종 Nav2 목표 (-2.79,1.83) 성공. 18:41:16 LOAD 완료, 18:41:18 도킹 전 자세 성공. 18:41:23 Papertowel_Docking이 Insufficient tabletop texture matches로 종료. cyclo_intelligence/docker/workspace/logs/table_docking/20261223T094123.684347Z_target_papertowel_58fd52/report.json의 완료된 처리 11회 모두 TF 확보, 텍스처 매칭 실패. 당시 원본 영상 없음.

2026-12-23T18:45:48+09:00

실패 후 정지 TF (-2.782753,1.843394,-17.139°), 저장 Nav2 목표 대비 약 1.87cm, 0.17°. 현 정지 영상 7/7 동일 실패 재현. 추가 9장 실시간 배율 .625에서 7~13개, 원본 해상도 5~10개로 cyclo_intelligence/replica_table_dock/{estimate.py,registration.py} 최소 15점 미달. targets/papertowel/{camera.json,model.json,left.png} 대비 교시 위치까지 전방 약 49cm·우측 약 7cm 추정, 동기 좌우 6쌍의 삼각측량으로 홀더 받침 약 49cm, 상판 모서리 약 48~53cm 차이 확인. cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py 정밀 접근 한계 35cm 밖. rev65에서 접근점을 후방 20cm 옮길 때 도킹으로 이어지는 범위를 검증하지 못함. 현재 비용지도 7장 원래 접근점 253, 10cm 후방 233. 추정 교시 위치에 가장 가까운 현재 연결 가능 NavFn 격자도 약 38cm, 정적 지도와 실측 사이 국소 차이 원인 미확정. 권장 — 주변 고정물과 지도/위치추정 정합 확인 후, 상판·홀더와 LiDAR를 교차 검증하는 별도 저속 접근으로 정밀 검출 영역 진입. 진단 기록 외 수정·제어·주행·재기동 없음.

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T18:40:44+09:00

내용 변경 관측 · SHA256 5a7994ca9169b3756c661e134481bab37eb1d997e70f46dd64acc514ec5191ff

[수집 파일](updates/files/5a7994ca9169b375/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml

2026-12-23T18:40:44+09:00

내용 변경 관측 · SHA256 d8545821cf72e8341b3e1f6b2391b4f1802adf797ec4eb950e4c265edd1d0bf8

[수집 파일](updates/files/d8545821cf72e834/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml)

## 변경 기록 · 2026-12-23 18:36 KST [페이퍼타월] — Cyclo 1807190 / Worker 463b907 복제 및 12/17 선택 접촉 판정, 12/22 그리퍼 0.05rad 기준. 1222_mission rev65 Run 45243a67-0096-4d22-bc52-84d4e36d7ace. 실험 Cyclo /var/log/bt_node/current에서 basket_1 주행, docking_pose, Basket_Docking(18:31:21), 추론 종료 자세 및 STOP 성공. Basket_gripper_close 명령 18:31:46.048, 18:32:03.287 우측 gripper_r_joint1만 target=1.00000 actual=0.91425 age=0.002s로 타임아웃. 오차 0.08575rad > 0.05rad, 접촉 판정 미설정. Basket_Clear 및 이후 두 지점 미실행. SG2 로그에 닫힘 블록 전 추론 중 18:31:38.809 및 18:31:45.881 우측 그리퍼 명령 제한 기록. 뒤의 17초 대기 중 추가 제한 기록 없음. 사후 232개 및 452개 표본에서 위치 중앙 0.91425, effort 659~661로 지속 부하와 일치하나 정상 파지인지 걸림인지는 미확인.

2026-12-23T18:40:44+09:00

실험 cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py의 명시적 접촉 잔차 허용 상한만 0.05 → 0.20rad. 실험 저장 API로 cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_4/main.xml의 Basket_gripper_close에만 gripper_contact_joint=gripper_r_joint1, gripper_contact_max_gap=0.20, gripper_contact_min_effort=100 적용(rev66). 원래 위치 판정은 양방향 0.05 유지, 추가 닫힘 부족 허용은 2초 명령 종료 후 속도 절대값 0.03rad/s 이하, effort 100 이상, 0.25초 이상 새 표본 지속 시만. 목표·힘·속도 명령 및 나머지 관절·블록·도킹·Nav2 불변.
검증 — 실험 설치 경로 TreeLoader와 모의 발행기로 새 XML 직접 확인. 실패 뒤 수신한 452개 그리퍼 표본에 팔 목표 도달을 가정한 재생에서 이전 미통과, 새 조건 약 2.8초에 통과. 과대 오차·오버슈트·이동·낮은 effort·중복·오래된 값·팔 오차 거부. 기존 XML 6개 해시 동일, manifest 리비전만 변경. 관련 테스트 86건 중 실험 포트 17100과 기본 7100 고정값이 다른 모의 Docker 테스트 2건 외 통과, 테스트 프로세스에서만 포트 기본값으로 재실행해 86/86 통과. 실물 동작·재시작·운영 수정 없음. 다음 Run부터 적용, 실물 파지 확인 필요.

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py

2026-12-23T18:35:34+09:00

내용 변경 관측 · SHA256 fcf5d9dae24fe87331cb11ac31f6e1209615c800e1acc3727a335cbe9c91faa9

[수집 파일](updates/files/fcf5d9dae24fe873/cyclo_intelligence/orchestrator/orchestrator/bt/actions/joint_control.py)

## Run 실패 · 1222_mission basket_1 45243a67-0096-4d22-bc52-84d4e36d7ace

2026-12-23T18:35:34+09:00

basket_1: Waypoint task failed


[수집 파일](updates/files/7330012be086e512/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/45243a67-0096-4d22-bc52-84d4e36d7ace.json)

## Run 실패 · 1222_mission  3391313e-c00d-45bb-9acd-a33eac33b8d0

2026-12-23T18:35:34+09:00

ROS response timed out


[수집 파일](updates/files/ec55d9015058ad74/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/3391313e-c00d-45bb-9acd-a33eac33b8d0.json)

## Run 상태 · 1222_mission · 45243a67-0096-4d22-bc52-84d4e36d7ace

2026-12-23T18:35:34+09:00

revision 65 · basket_1: Waypoint task failed

## Run 실패 · 1222_mission papercore_1 e10945ad-b8b4-4a21-898f-e95f62fab5c8

2026-12-23T18:30:24+09:00

papercore_1: Waypoint task failed


[수집 파일](updates/files/3a04715ffa7ac9e2/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/e10945ad-b8b4-4a21-898f-e95f62fab5c8.json)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/actions/wait_for_fresh_scan.py

2026-12-23T18:20:04+09:00

내용 변경 관측 · SHA256 541bca3e832e76f8a96eb55170f2ca2c072a6397e7bba2886a39067b1bc57bde

[수집 파일](updates/files/541bca3e832e76f8/cyclo_intelligence/orchestrator/orchestrator/bt/actions/wait_for_fresh_scan.py)

## 변경 기록 · 2026-12-23 18:15 KST [페이퍼타월] — 1222_mission rev62 → 65, Run 1b405f24-0c5c-4db8-8520-bab374c07d08 이후 papertowel_1 접근 2단계 적용. Cyclo 1807190 / Worker 463b907 복제 기준. 원래 제안된 후방 20cm·우측 40cm 지점도 18:10~11 재검사에서 비용 253 및 208로 변경. 실험 비용지도 3차례 27개에서 모두 비용 0으로 연결된 통로 (-2.710000, 0.420000)를 papertowel_approach로 선정. 실험 Cyclo 저장 API로 cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/{locals/waypoint_5/main.xml,global.xml,mission.json}에 중간점과 재관측 작업 추가, papertowel_1은 원래 yaw -0.296157062를 유지하고 20cm 후방 (-2.789159054,1.825789049)으로 이동. 중간점 도착 후 마지막 구간에서 기존 Papertowel_Load를 1회 병행. 기존 로컬 XML 5개 해시 동일, Basket LiDAR 목표·도킹, PaperTowel 시각 도킹, Nav2 거리·유효성 검사·반경 40cm, 운영 미변경.

2026-12-23T18:20:04+09:00

cyclo_intelligence/orchestrator/orchestrator/bt/actions/wait_for_fresh_scan.py 신규. 중간점 Task의 WaitForFreshScan이 0.25초 이상 정지 오도메트리, 정지 후 0.1초 이상 간격의 유효 /scan과 첫 관측보다 0.25초 이상 뒤의 /global_costmap/costmap 확인 후 구독 해제. 5초 만료 시 실패, Pause 뒤 새로 관측. 기존 mission_approach.xml이 다음 독립 목표를 다시 계획·검증. 장애물 강제 삭제 없음. 실험 설치 경로 카탈로그·로더 및 무이동 실제 센서 확인 3/3 성공(0.535~0.612초, 잔여 구독 0), 구독 종료 중 Zenoh 콜백 로그 1회. 모의 정지·이동·지연·무효·타임아웃·일시정지·정리 검사 통과. 저장한 전체/마지막 3개/마지막 2개/최종 단독 Run 계획 검증. 18:14 현재 위치→중간점 실제 NavFn 무이동 계산 2회 119점 3.105m, IsPathValid 각 2회 통과. 중간점→최종점은 정적 지도 및 초기 13개 비용지도에서 격자 연결, 이후 14개에서 차단. 18:14 현 위치의 전역 지도에서 가상 중간점 출발 시에도 최종점 비용 253 및 208. 실제 중간점에서 재관측 후 경로 생성·도킹은 미검증. 실물 이동, Run, 서비스 재시작, 임시 파일 없음. UI에서 65 다시 로드 후 두 지점 모두 선택 필요.

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json

2026-12-23T18:14:54+09:00

내용 변경 관측 · SHA256 2bbfa434a416f02105df3cc2e5d80ccf0eed94593e5c68ec6fc0d535c1bf22d5

[수집 파일](updates/files/2bbfa434a416f021/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_5/main.xml

2026-12-23T18:14:54+09:00

내용 변경 관측 · SHA256 75cc39f562a41bccae63ade5bab55825f34d46ea6ea00c4b814a36e83696622e

[수집 파일](updates/files/75cc39f562a41bcc/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/locals/waypoint_5/main.xml)

## 파일 변경 · cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/global.xml

2026-12-23T18:14:54+09:00

내용 변경 관측 · SHA256 2b26828a70cbd999f8dfbd328eace18ac5e85933a8c5aead75d8cb56de47d1b5

[수집 파일](updates/files/2b26828a70cbd999/cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/global.xml)

## 변경 기록 · 2026-12-23 18:08 KST [페이퍼타월] — 1222_mission rev62 Run 1b405f24-0c5c-4db8-8520-bab374c07d08 원인 분석만. Cyclo 1807190 / Worker 463b907 복제. 실험 Cyclo /var/log/bt_node/current 18:02:11 Basket_Docking 성공, 18:02:41 Basket_Clear와 전체 트리 성공. 다음 papertowel_1 TravelWithTask의 ReturnToWaypoint에서 18:02:49 status 6 / 208 NO_VALID_PATH. 실험 Worker /root/.ros/log/planner_server_6376_1798014172265.log에 (-0.27,1.14) → (-2.60,1.77) 7회 계획 실패. cyclo_intelligence/docker/workspace/navigation/missions/room_yw_1208_crop/1222_mission/mission.json 원래 목표 (-2.597866,1.767420), yaw -0.296157. 정적 장애물 셀 중심까지 0.335m로 반경 0.4m 미만. 실패 후 /global_costmap/costmap_raw 13/13 및 8/8 목표 셀 (57,84) 비용 253. NavFn tolerance 0.0. 첫 관측에서 목표방향 15/20cm 후방은 비용 216/0, 이후 (-2.785,1.947) 등 추가 장애물 셀로 모두 253. 실패 순간 동적 셀 이력 부재, 현 관측만으로 반사·가림·실물 판별 불가.

2026-12-23T18:09:44+09:00

정지 상태 ComputePathToPose·IsPathValid 진단만 수행. 원점과 후방 10~30cm 후보 208 재현. 후방 20cm + 우측 40cm 가상 중간점은 4.257m 164점, 두 번 검증 성공. 최종 도킹 후보로 직접 사용하지 않고 중간점 재관측 후 안전한 접근점 재계획을 권장. Basket LiDAR 도킹·미션·코드·실행 설정 변경 및 실물 이동 없음. 임시 파일 없음.

## Run 실패 · 1222_mission papertowel_1 1b405f24-0c5c-4db8-8520-bab374c07d08

2026-12-23T18:04:34+09:00

papertowel_1: Waypoint task failed


[수집 파일](updates/files/16abfc15c2c69430/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/1b405f24-0c5c-4db8-8520-bab374c07d08.json)

## Run 상태 · 1222_mission · 1b405f24-0c5c-4db8-8520-bab374c07d08

2026-12-23T18:04:34+09:00

revision 62 · papertowel_1: Waypoint task failed

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py

2026-12-23T17:54:14+09:00

내용 변경 관측 · SHA256 c310f6363dd0e7d267084effebf15b503cfa6c566d4ab578ff3c78d552f3f7fc

[수집 파일](updates/files/c310f6363dd0e7d2/cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py)

## 변경 기록 · 2026-12-23 17:51 KST [페이퍼타월] — 1222_mission rev62 basket_1, Run c68fb9ad-a6a2-440d-94cf-3d3c4adfff02의 선반 방향 검증 실패 후 사용자 지정 최종 위치에서 Basket 도킹 교시. Cyclo 1807190 / Worker 463b907 복제 기준. 17:44:37 KST 실제 목표(이전 17:40 타당성 측정 위치와 다름)에서 정지 오도메트리 602건, /scan_right 179건, 좌측 헤드 정류 영상 10장과 TF 확인. cyclo_intelligence/replica_table_dock/targets/basket/lidar_goal.json에 base_link 기준 정면/우측 수직거리 0.452983/2.865093m, 법선각 0.029878/-1.541488rad, 카메라 K·TF와 바구니 테두리 4변 저장.

2026-12-23T17:54:14+09:00

cyclo_intelligence/replica_table_dock/basket_lidar.py에 정면 기준 우측 구간 분리, 두 직선의 거리·방향 정합, 가림·불일치 거부, 마지막 정지 후 테두리 부호·공통 이동 검증(보정 후 축별 9px 이내) 추가. cyclo_intelligence/orchestrator/orchestrator/bt/docking/basket_runtime.py에 /scan_right 피드백, 최초 0.3초 정지·3스캔, 연속성 재확인, /scan 기존 SG2 충돌 검사와 제어권·정지·일시정지 유지. XY 10mm, yaw 1도, 최대 0.05m/s·0.10rad/s, 유효시간 0.5초, 0.7초 이상 5회 이상 새 정지 영상 확인. 바구니 불일치·신호 단절·시간 초과 시 실패, 자동 시각 전환 및 후속 추론 진행 없음. cyclo_intelligence/orchestrator/orchestrator/bt/actions/table_dock.py에서 실험 basket 블록 전체에 기본 적용, 명시적 REPLICA_BASKET_DOCK=vision으로 종전 방식 선택 가능. Nav2 접근점, 미션 XML, 다른 타깃과 운영 환경은 유지.
검증 — 교시 179/179(스캔 계산 중앙 약 4.5ms)와 10/10, 별도 실시간 정지 관측 120/120·6/6(목표 오차 중앙 x -0.554mm, y +0.425mm, yaw +0.016도). 관측 종료 시 진단 구독자 Zenoh 콜백 로그, 종료 코드 0. 교시 스캔 변환·잡음 합성 150/150 및 접근 오차 가정(+134,-57mm,+0.037rad) 무발행 모의 제어에서 허용 범위 정지. 면 누락·중복, 무지·위치 이동·다른 대상 영상, 오래된 스캔, 충돌·시간 초과 거부. 실험 Cyclo 설치 경로에서 새 런타임 로딩과 기존 도킹 테스트 86건 통과. 임시 캡처 2개 삭제. BT 유휴 시 연결, 다음 실행부터 적용. 재시작·이동·실추론 없음. 실제 접근 중 가림, 고정면의 지속성, 최종 주행 반복정확도와 팔 작업은 미검증.

## 파일 변경 · cyclo_intelligence/replica_table_dock/basket_lidar.py

2026-12-23T17:49:04+09:00

내용 변경 관측 · SHA256 12fceefe122111d50b7d0ce17b3ecc59ffc23b988443a0fdcac7dd7f846d277a

[수집 파일](updates/files/12fceefe122111d5/cyclo_intelligence/replica_table_dock/basket_lidar.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/basket_runtime.py

2026-12-23T17:49:04+09:00

내용 변경 관측 · SHA256 3d78f521b5262a393b5157f61fde8256af3598dd24448b0b793e1f7fd367af52

[수집 파일](updates/files/3d78f521b5262a39/cyclo_intelligence/orchestrator/orchestrator/bt/docking/basket_runtime.py)

## 변경 기록 · 2026-12-23 17:40 KST [페이퍼타월] — 1222_mission rev62 basket_1, Run c68fb9ad-a6a2-440d-94cf-3d3c4adfff02 이후 선반 앞 모서리 방향 거부를 대체할 LiDAR 도킹 타당성 검토. Cyclo 1807190, Worker 463b907 실험 구성. 코드·설정·미션 변경 및 로봇 동작 없음. 현재 정지 위치(map 약 -0.159, 1.267, -13.64°)에서 /scan_right를 base_link로 변환해 직선 후보 탐색 후 같은 영역 내 점들로 매 프레임 직선 피팅. 6초 179/179와 후속 3.5초 104/104 모두 두 선분 검출. 1차 정면 수직거리 436.6 mm, 관측 길이 1.88 m, 우측 2971.2 mm, 길이 1.24 m, 두 선 각도 90.055°. 1차 거리 중앙값 대비 2차 절대편차 95백분위 1.28/1.85 mm. /scan의 정면 인접 단차 약 4~5 cm, /scan_left의 좌측 벽도 보조 검증 후보. 같은 정지 위치의 반복성만 확인. 앞선 Run의 동기화 스캔과 교시 자세에서의 실측 기준값이 없어 실제 도착 오차·가림·벽과 바구니의 상대 고정 여부 미확정. 제안은 실제 목표에서 두 면과 바구니의 관계를 교시하고 무이동 검증 후 기존 충돌 검사와 별도의 대상 확인을 유지하는 방식. 기록 외 임시 파일 없음.

2026-12-23T17:43:54+09:00



## Run 실패 · 1222_mission basket_1 c68fb9ad-a6a2-440d-94cf-3d3c4adfff02

2026-12-23T17:28:24+09:00

basket_1: Waypoint task failed


[수집 파일](updates/files/e55b82a2161415f0/cyclo_intelligence/docker/workspace/navigation/.papertowel_run_issues/c68fb9ad-a6a2-440d-94cf-3d3c4adfff02.json)

## 도킹 진단 · 20261223T082406.976279Z_target_basket_14cabe

2026-12-23T17:28:24+09:00

Docking feedback unavailable: shelf_front_left: Inconsistent fixture edge direction
shelf_front_left: Inconsistent fixture edge direction

[수집 파일](updates/files/41ec216b0a453be4/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T082406.976279Z_target_basket_14cabe/report.json)

## Run 상태 · 1222_mission · c68fb9ad-a6a2-440d-94cf-3d3c4adfff02

2026-12-23T17:28:24+09:00

revision 62 · basket_1: Waypoint task failed

## 변경 기록 · 2026-12-23 17:27 KST [페이퍼타월] — 1222_mission rev62 basket_1, Run c68fb9ad-a6a2-440d-94cf-3d3c4adfff02. Cyclo 1807190 복제 및 16:48 실험 선반 검출 기준. 17:23:59 TravelWithTask, 17:24:01 docking_pose 성공. 17:24:07 Basket_Docking 초기 정지 탐색 실패. cyclo_intelligence/docker/workspace/logs/table_docking/20261223T082406.976279Z_target_basket_14cabe/report.json의 25회 모두 shelf_front_left 방향 불일치, 검출 31.9~82.3 ms, TF 시도 0회. cyclo_intelligence/replica_table_dock/fixed_junctions.py의 acquire_basket은 뒤 모서리 축 보정에 앞 모서리 성공을 요구. 첫 영상에서 앞쪽 긴 변 차이 2.45°, 약 6.31 px 짧은 변 차이 16.32°로 내적 0.98 기준(11.48°) 초과.

2026-12-23T17:28:24+09:00

분석 전용 실험 — 저장 영상에서 교시 카메라 외부 파라미터 및 수평 이동 가정으로 거친 선반 3점 기반 시점 추정 후 3D 선분 재투영, 기존 방향·네 번째 교차점·ViSP·윤곽 검사 유지. 단독으로 신규 10/10, 과거 5/31. 앞 모서리 방향 거부 시에만 보조 적용해 신규 10/10 및 과거 31/31, 가림·오대상·빈 영상 19건 거부. 17:26경 별도 정지 상태 영상·TF 수동 구독에서 결합 방식 6회 탐색 및 후속 24회 통과(실패 당시와 동일 자세 보장 안 됨). 구독 종료 무렵 TF·odom SubscriberCallback 오류 2건. 신규 시점·연속 이동·실제 도달 정밀도 미검증. 반복 운용은 선반의 고정 표식과 기존 윤곽 교차 검증 권장. 실행 파일 변경·실물 명령·배포 없음.

## Run 상태 · 1222_mission · cfdedc98-5ce2-4544-bdd0-99c476ddd5ca

2026-12-23T16:55:53+09:00

revision 62 · ROS response timed out

## 파일 변경 · cyclo_intelligence/replica_table_dock/fixed_junctions.py

2026-12-23T16:50:43+09:00

내용 변경 관측 · SHA256 dd969235cd422ca86ab943ca0bc6f996ee689b46b7a57f7e62f07503d03d25f5

[수집 파일](updates/files/dd969235cd422ca8/cyclo_intelligence/replica_table_dock/fixed_junctions.py)

## 변경 기록 · 2026-12-23 16:48 KST [페이퍼타월] — 1222_mission rev62 basket_1, Run 50f987cd-906d-4501-af3e-27a0bfab60cc, Cyclo 1807190 기반 실험 Basket 16:23 대비. 교시와 다른 왼쪽 변의 기울기와 하단 손잡이 오인식을 함께 해결하기 위해 16:38 메모리 시험 방식을 적용했다. cyclo_intelligence/replica_table_dock/fixed_junctions.py의 candidate_edges, acquire_basket, match 및 같은 디렉터리 README.md 수정. Basket 최초 탐색 시에만 앞뒤 모서리 방향에 맞춰 탐색선을 돌리고 상단 브래킷의 분리된 후보 최대 4개를 비교한다. 네 번째 모서리와 재투영 검증을 통과한 후보가 정확히 1개일 때만 기존 ViSP 및 윤곽 검사로 전달한다. 이전 자세 추적, Bin 단일 후보 방식, 시간·오차·속도·LiDAR 조건 유지.

2026-12-23T16:50:43+09:00

실험 Cyclo 실행 경로 SHA256 일치(dd969235cd42), 미션 유휴 상태에서 적용해 다음 Run부터 사용. 이전 21장과 최신 정상 판독 10장 독립 검출과 연속 재생 각 31/31 통과. 불완전한 010_raw.png 제외. 가림·다른 대상·무지 12건 및 복수 유효 후보 모의 시험 거부, Bin 기준 영상과 도킹 테스트 60건 통과. 실험용 별도 진단에서 실제 spawn 작업 프로세스 및 정지 헤드 영상·TF·오도메트리 사용. 1차 초기 12회 최대 202 ms, 후속 48회 최대 197 ms. 측정 종료 중 진단용 ROS 구독 스레드 InvalidHandle로 측정 코드 종료 순서를 고친 뒤 2차 초기 16회 최대 231 ms, 후속 64회 최대 173 ms, 정상 종료. 2차 별도 작업 프로세스 준비 964 ms. 촬영부터 초기 탐색 완료 및 후속 촬영부터 해당 시각 TF 기반 위치 계산까지 측정, 실제 서보·스캔 최종 검사·발행 미포함. 이동·추론·재시작 없음. 실제 이동 시의 연속 추적과 부하 및 최종 도착은 미검증. 별도 시험 파일 미생성.

## 변경 기록 · 2026-12-23 16:38 KST [페이퍼타월] — 1222_mission rev62 basket_1, Run 50f987cd-906d-4501-af3e-27a0bfab60cc. Cyclo 1807190 기반 실험 16:23 선반 고정 교차점 도킹 진단(실행 소스 변경 없음). 16:34:59 TravelWithTask·docking_pose 성공, 16:35:04 Basket_Docking 실패. cyclo_intelligence/docker/workspace/logs/table_docking/20261223T073504.600054Z_target_basket_1d7883/에 완전한 영상 10장, 불완전한 010_raw.png, report.json 없음. cyclo_intelligence/replica_table_dock/fixed_junctions.py의 acquire는 교시 에지 방향을 고정하고 점별 최상위 후보 하나만 채택. 10/10 shelf_rear_left 방향 검사 실패(교시 수직 대비 -12.47°, 실제 -0.16~0.10°, 내적 0.98은 약 11.48°). 앞뒤 모서리 방향만으로 탐색을 보정해도 10/10 하단 손잡이를 위 브래킷으로 오인해 네 번째 검증 거부. 첫 장 점수 1.505 대 1.486.

2026-12-23T16:40:23+09:00

제안 및 메모리 검증 — 실험 Cyclo 별도 Python 프로세스에서만 Basket 앞뒤 모서리 방향으로 왼쪽 변의 탐색 축을 설정하고 브래킷 상위 4개 이내에서 네 번째 교차점·재투영 검사를 유일하게 만족하는 후보를 선택. ViSP·선반·흰 바구니 윤곽 및 기한 유지. 신규 10장 및 이전 21장 총 31/31 독립 재검출·추적 통과. 기준점 가림 9건·다른 대상 및 무지 화면 3건 거부. Bin 교시 영상 통과. 현 위치에서 헤드 영상·TF·오도메트리 수동 구독으로 정지 초기 탐색 6/6(165~201 ms), 후속 확인 22/22(121~152 ms), 추정 X 170.6 mm, Y -109.9 mm, yaw 7.00°. 실제 도킹·제어·추론·재시작·배포 없음. 이동 경로 전 구간과 반복 접근은 미검증. 이미지 저장 종료 전 진단 스레드가 중단될 가능성은 별도 검토 사항.

## Run 상태 · 1222_mission · 50f987cd-906d-4501-af3e-27a0bfab60cc

2026-12-23T16:35:13+09:00

revision 62 · basket_1: Waypoint task failed

## 변경 기록 · 2026-12-23 16:27 KST [페이퍼타월] — 1222_mission 등 실험 Mission Canvas Design의 Qwen 규칙 편집. 기준 Cyclo feature-demo-prep 1807190 및 기존 실험 작업 트리. description/start_condition 등 5개 속성은 서버에 저장되나 Design에 입력 경로가 없었음. cyclo_intelligence/orchestrator/ui/src 아래 features/mapWorkspace/lib/missionConditions.js, features/mapWorkspace/presentation/buildWorkspaceHud.js, features/missionCanvas/components/stages/DesignStageHud.js, features/missionCanvas/hooks/useDesignEditingControllers.js: 선택된 미션의 메타데이터·변경 이력·기존 Save의 리비전 검사와 연결. Qwen mission rules, 필드당 최대 4000자. 새 기본값이나 실물 실행 변경 없음. pages/AutonomyStudioPage.test.js 모의 UI 통합검사 1건 통과(수정·저장·다른 미션 분리·다시 열기 및 기존 메타데이터 보존).

2026-12-23T16:30:03+09:00

배포 — cyclo_intelligence/orchestrator/ui/replica-build/{asset-manifest.json,index.html,static/css/{771.8820856f.chunk.css,main.06992174.css},static/js/{771.03263750.chunk.js,main.e73955b4.js,main.e73955b4.js.LICENSE.txt}}와 robotis_1022_replica-cyclo nginx 정적 파일에 반영. 실험 17080에서 HTML/manifest/참조 19개 일치, 1222_mission rev62 읽기 확인. 기존 InferenceControlPanel 훅 빌드 경고. 서버·하드웨어 재시작 및 실제 미션 쓰기/자동 실행 없음. 로봇 영상 판정·노트북 렌더링은 시험하지 않음. 임시 빌드/검사 디렉터리 정리.

## 파일 변경 · cyclo_intelligence/replica_table_dock/rails.py

2026-12-23T16:24:53+09:00

내용 변경 관측 · SHA256 ee81ba16e78ab72a1dc9b539736d086639f2424c74628393c44c08e0efc2aa1b

[수집 파일](updates/files/ee81ba16e78ab72a/cyclo_intelligence/replica_table_dock/rails.py)

## 파일 변경 · cyclo_intelligence/replica_table_dock/fixed_junctions.py

2026-12-23T16:24:53+09:00

내용 변경 관측 · SHA256 0cd81824f9e0e36442659ed029f9a3e66cba9583af873225baa2760b91a92502

[수집 파일](updates/files/0cd81824f9e0e364/cyclo_intelligence/replica_table_dock/fixed_junctions.py)

## 파일 변경 · cyclo_intelligence/replica_table_dock/estimate.py

2026-12-23T16:24:53+09:00

내용 변경 관측 · SHA256 70a39802042d2909e56457416068651893c68f55ca1ec1f758591c5db64ae69a

[수집 파일](updates/files/70a39802042d2909/cyclo_intelligence/replica_table_dock/estimate.py)

## 변경 기록 · 2026-12-23 16:23 KST [페이퍼타월] — 1222_mission rev62 basket_1, Run 1394ef20-4a07-4b47-bcbf-90c12e611085. Cyclo 1807190 복제 및 실험 16:05 Basket 기준. 15회 모두 반복 슬롯과 선반 대응점 부족으로 정지 탐색 실패. 슬롯 간격 조정은 자세 일관성이 낮아 채택하지 않음.

2026-12-23T16:24:53+09:00

cyclo_intelligence/replica_table_dock/ 아래 fixed_junctions.py, rails.py, estimate.py 및 targets/basket/fixture/{features.json,model.json,table.cao,left.png,right.png,camera.json}와 README.md 변경·추가. 마지막 영상 2개와 카메라 정보는 한 단계 위 기존 교시 파일의 상대 링크. 선반 상판 왼쪽 뒤·앞 모서리와 중앙 브래킷으로 자세 추정, 하부 서랍 손잡이 교차점 별도 확인 후 4점 보정. Basket에만 AP3P 후보 비교 적용(독립 촬영에서 기존 SQPnP가 잘못된 자세를 선택함). Bin의 기존 해법 유지. 선반 전면 긴 윤곽과 ViSP 검증. 흰 바구니는 별도 윤곽 3개로만 검사하며 왼쪽 벽을 좌우 영상에서 재교시. 슬롯·바구니 위치로 베이스 자세를 추정하지 않음. 4번째 오차 5 px, 최종 2 px, 윤곽 지지율 65%, XY 10 mm, yaw 1°, 정지 탐색 800 ms, 제어 500 ms, LiDAR 및 0.05 m/s 유지.
적용·검증 — 실험 Cyclo의 연동 소스에 반영. 미션·Nav2·실행 중 컨테이너 설정 변경 없음. 교시·독립 촬영·기존 접근 3장과 보존된 053508/065111/071022 실패 원본 18장 합계 21장 모두 독립 검출 및 투영 추적 통과. 두 방식 차이 최대 XY 1.09 mm, yaw 0.062° 이내(교시 TF 기준). 4번째 기준점·선반·흰 바구니를 각각 가린 9건, 다른 대상 및 무지 화면 3건 거부. Bin 기준 영상 통과, 도킹 관련 테스트 60건 통과. 실시간 정지 헤드 영상·촬영 시각 TF·오도메트리로 최초 탐색 196 ms, 새 영상 39/39 통과(120~191 ms), 최대-최소 차이 X 1.25 mm, Y 0.90 mm, yaw 0.064°. 임시 검증 폴더 정리. 사용자 선택으로 실물 이동·추론 없음. 실제 도킹 중 전체 궤적과 최종 정밀도 미검증. 서랍은 닫힌 상태여야 하며 하단 교차점이 잘리거나 바구니 윤곽이 다르면 거부 가능.

## 도킹 진단 · 20261223T071022.562650Z_target_basket_87a647

2026-12-23T16:14:43+09:00

Docking feedback unavailable: Missing crate or shelf bracket correspondences: [4, 1, 3]
Missing crate or shelf bracket correspondences: [4, 0, 5]
Missing crate or shelf bracket correspondences: [4, 1, 3]

[수집 파일](updates/files/22501c56e5bedfa8/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T071022.562650Z_target_basket_87a647/report.json)

## Run 상태 · 1222_mission · 1394ef20-4a07-4b47-bcbf-90c12e611085

2026-12-23T16:14:43+09:00

revision 62 · basket_1: Waypoint task failed

## 변경 기록 · 2026-12-23 16:13 KST [페이퍼타월] — 1222_mission rev62, basket_1, Run 1394ef20-4a07-4b47-bcbf-90c12e611085 원인 분석. 16:10:17 TravelWithTask와 docking_pose 성공, Basket_Docking 정지 탐색 15건 중 [4,1,3] 12건, [4,0,5] 3건으로 3초 피드백 단절. 검출 97.7~154.2 ms. 자료 cyclo_intelligence/docker/workspace/logs/table_docking/20261223T071022.562650Z_target_basket_87a647/report.json 및 원본 8장.

2026-12-23T16:14:43+09:00

실험 Cyclo 1807190 기반 최신 실행 경로 확인. cyclo_intelligence/replica_table_dock/basket_registration.py의 반복 슬롯 24 px 구간당 1점 선택이 우측 후보 (898,557), (904,557), (909,557)를 1개로 줄여 rails.py의 각 영역 2점 이상 조건을 충족할 수 없었음. Papercore 정지 탐색 및 분리 작업자는 적용됨. Bin의 fixed_junctions.py 3+1 독립 검증은 적용되지 않음.
오프라인 메모리 시험만 수행. 12 px 고정 시 신규 8/8 최초 검출, 기존 10/12. 대응점 부족에만 12 px 재시도 시 신규 8/8, 기존 12/12이나 동일 영상의 독립 재검출과 연속 추적 사이 카메라 좌표계 자세 추정 차이 최대 23.35 mm, 1.84도. 실제 도킹 오차 측정값이 아님. 채택 보류. 선반 고정 구조의 독립 교차점과 추가 검증 우선 권장. 실행 코드·설정·운영 환경 변경 및 로봇 구동 없음.

## 변경 기록 · 2026-12-23 16:05 KST — Cyclo 1807190 및 15:59 실험 Basket 다중 크기 탐색, 기존 Papercore 정지 탐색 기준. Run ff0f3253-7acb-49ff-bfc5-d112e02cfdf6의 Basket_Docking에서 검출 완료 시간이 기록된 7건 전부 촬영 후 최소 512.4~724.2 ms 소요. TF 7건 모두 확보. 당시 원본은 남지 않아 당시 윤곽 판정은 미확정. 이후 정지 상태에서 새로 수신한 영상에서 축소 탐색 후 흰 바구니 왼쪽 윤곽 지지가 0.40~0.56인 현상 재현.

2026-12-23T16:09:33+09:00

cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py — Basket에 기존 정지 확인(0.3초) 및 분리된 단일 영상 작업 프로세스 적용. 800 ms 탐색은 초기 위치 참조에만 사용하고 완료 후 촬영한 영상으로 재검출. 제어 기한 500 ms, 촬영 시각 TF, LiDAR, 오도메트리, XY 10 mm, 피드백 단절 3초 유지. 검출 기한 초과 시 기존 진단 버퍼에 원본과 단계 추가.
cyclo_intelligence/replica_table_dock/estimate.py — 기존 Basket 윤곽 검증 중 흰 바구니 왼쪽 선분만 원래 지지율 32% 이상 65% 미만이고 나머지 두 선분이 각각 90% 이상일 때 바깥쪽 2 px에서 밝기 방향까지 확인해 80% 이상일 때만 보완 허용. 좌표 추정과 다른 기준점 검증 불변.
검증 및 배포 — 실험 Cyclo의 실행 경로 SHA256 일치 확인. 도킹 기한 및 파이프라인 22건 통과. 기존 영상 12장 통과, 다른 대상 및 빈 영상 거부. 실제 정지 상태의 좌측 헤드 영상 및 TF·오도메트리 구독에서 1차 12장 중 2장 거부 후 추적 재개, 후속 40장 중 탐색 1장(223 ms) 및 재확인·추적 39장(촬영부터 평면 오차 계산까지 129~295 ms) 연속 성공. 진단 구독 종료 시 Zenoh 콜백 경고 발생, 진단 프로세스 종료 확인. 실제 Run 부하와 도킹 이동은 미검증. 다음 실험 BT 시작 시 적용, 실물 명령·컨테이너 재시작·운영 환경 변경 없음.

## 파일 변경 · reports/tools/update_papertowel.py

2026-12-23T16:04:22+09:00

내용 변경 관측 · SHA256 eef64d9bce4b9a8236cc1d26921e82982c6e828dd69e8147f5d87f7a18eddade

[수집 파일](updates/files/eef64d9bce4b9a82/reports/tools/update_papertowel.py)

## 파일 변경 · cyclo_intelligence/replica_table_dock/estimate.py

2026-12-23T16:04:22+09:00

내용 변경 관측 · SHA256 c81e6dcdbffcb1b5173c38f8ae7030246cd35c40c4119723b3400a1053e0a379

[수집 파일](updates/files/c81e6dcdbffcb1b5/cyclo_intelligence/replica_table_dock/estimate.py)

## 파일 변경 · cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py

2026-12-23T16:04:22+09:00

내용 변경 관측 · SHA256 0458cc74bfbf272131291901c0e170532a03568481d16eb3b460e7f66b097c82

[수집 파일](updates/files/0458cc74bfbf2721/cyclo_intelligence/orchestrator/orchestrator/bt/docking/table_runtime.py)

## Run 상태 · 1222_mission · ff0f3253-7acb-49ff-bfc5-d112e02cfdf6

2026-12-23T16:04:22+09:00

revision 62 · basket_1: Waypoint task failed

## 변경 기록 · 2026-12-23 KST — [페이퍼타월] 월간 보고서에 후속 장애와 변경 기록 자동 누적. 기준은 15:59 실험 문서 스냅샷 및 Cyclo 1807190 복제본. reports/tools/update_papertowel.py가 실험 CHANGELOG, 대상별 도킹 report.json, 문서에 포함한 구현과 미션 XML의 변경을 읽고 UPDATES.md/html, 버전별 파일, SHA256SUMS 및 기존 ZIP을 갱신한다. lab start는 실험 전용 사용자 타이머를 재등록한다. cyclo_intelligence/docker/supervisor_api/{canvas_run.py,papertowel_issue.py}는 종결 처리 뒤 인식 가능한 페이퍼타월 Run 실패를 파일로 남기며 이 경로는 새 API 프로세스부터 동작한다. AGENTS.md에 이후 작업·사용자 관찰의 기록 규칙을 추가했다.

2026-12-23T16:04:22+09:00

검증 — 실험 컨테이너의 기존 Canvas 모의 회귀 26건 통과. 임시 폴더에서 타깃 미션 실패 보존·다른 미션 제외 확인. 1022 사용자 타이머 5분 간격 활성, 16:03 KST 첫 예약 실행 확인. 보고서 타이머는 실험 파일과 로컬 상태 GET을 이용한다. 기존 API는 새 프로세스부터 종결 실패 파일을 추가하며 작업 중인 1022의 서비스는 이 문서화를 위해 재시작하지 않았다.

## 파일 변경 · reports/tools/update_papertowel.py

2026-12-23T16:02:49+09:00

내용 변경 관측 · SHA256 1d4986fe0418a551d4c53661bc7513713c0182297bc7c7fff33de2276f74bfb9

[수집 파일](updates/files/1d4986fe0418a551/reports/tools/update_papertowel.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/papertowel_issue.py

2026-12-23T16:02:49+09:00

내용 변경 관측 · SHA256 77ecbe0a00d960c2c6f50c7c93525ff5cd6f04611ec1a44ce4ac414aa6b64bb9

[수집 파일](updates/files/77ecbe0a00d960c2/cyclo_intelligence/docker/supervisor_api/papertowel_issue.py)

## 파일 변경 · cyclo_intelligence/docker/supervisor_api/canvas_run.py

2026-12-23T16:02:49+09:00

내용 변경 관측 · SHA256 a116815f0e5a48d14e376a8e69e07e19ebbc4ede6d3a173a5b82186dd907dfa3

[수집 파일](updates/files/a116815f0e5a48d1/cyclo_intelligence/docker/supervisor_api/canvas_run.py)

## 도킹 진단 · 20261223T070028.134555Z_target_basket_e7ba8c

2026-12-23T16:02:49+09:00

Docking feedback unavailable: Frame expired before vision completed


[수집 파일](updates/files/7726d823b43c615e/cyclo_intelligence/docker/workspace/logs/table_docking/20261223T070028.134555Z_target_basket_e7ba8c/report.json)

## 변경 기록 · 2026-12-23 KST — [페이퍼타월] 월간 보고서에 후속 장애와 변경 기록 자동 누적. 기준은 15:59 실험 문서 스냅샷 및 Cyclo 1807190 복제본. reports/tools/update_papertowel.py가 실험 CHANGELOG, 대상별 도킹 report.json, 문서에 포함한 구현과 미션 XML의 변경을 읽고 UPDATES.md/html, 버전별 파일, SHA256SUMS 및 기존 ZIP을 갱신한다. lab start는 실험 전용 사용자 타이머를 재등록한다. cyclo_intelligence/docker/supervisor_api/{canvas_run.py,papertowel_issue.py}는 종결 처리 뒤 인식 가능한 페이퍼타월 Run 실패를 파일로 남기며 이 경로는 새 API 프로세스부터 동작한다. AGENTS.md에 이후 작업·사용자 관찰의 기록 규칙을 추가했다.

2026-12-23T16:02:49+09:00



## 변경 기록 · 2026-12-23 16:00 KST — 1022 페이퍼타월 미션 월간 기술 보고서와 소스 검토용 ZIP 작성. 운영 복제 Cyclo 1807190 / AI Worker 463b907 및 이전 12월 3일 main 실험 보존 기록 기준. reports/papertowel-1022-20261223/{REPORT,MISSION,FILES}.{html,md}, README.txt, source/, SHA256SUMS.txt와 reports/papertowel-1022-20261223.zip. 12월 23일 15:59까지의 변경·진단, rev62 블록 실제 값, 선별 교시 자료와 실측·재생 구분 포함. ZIP 238개 항목 CRC·개별 내용 해시, 검토 시점 원본 일치 및 HTML 상대 링크 확인. 문서 전용.

2026-12-23T16:02:49+09:00


