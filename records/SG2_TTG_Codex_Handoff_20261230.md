# SG2 실물 검증 인계서 | Cyclo feature-add-ttg × AI Worker main

작성일 2026-12-30 · 대상 장비 `ffw_sg2_rev1` · 수신자 SG2 로봇 PC의 Codex 세션

## 1. SG2 세션이 맡을 일

**공식 AI Worker main을 수정하지 않은 SG2에서 개인 포크의 TTG 기능이 촉각 센서나 SH5 전용 코드 없이 동작하는지 검증해 주세요.** 회사 Cyclo Intelligence main에 병합을 제안하기 전의 호환성 검증입니다. 한국어로 결과를 보고해 주세요.

가장 중요한 질문은 세 가지입니다.

1. **기존 기능** — 일반 SG2 모델의 추론과 기존 관절·그리퍼 기반 `ArmStateGate`가 그대로 동작하는가?
2. **신규 기능** — SG2용 TTG 학습 모델의 실제 예측이 Cyclo를 거쳐 Autonomy Studio의 BT까지 전달되고 설정한 조건에서만 다음 블록으로 넘어가는가?
3. **실기 안전과 작업 성공** — 성공·실패·사용자 중지 후 추론이 실제로 멈추고, 작업이 끝나기 전에 Gate가 통과하지 않는가?

**처음에는 읽기 전용으로 환경과 모델을 확인하고, 확인한 사실과 막힌 항목을 먼저 알려 주세요.** 이 문서만으로 로봇 구동이 승인되지는 않습니다. 현장 사용자가 시험할 작업·모델·동작 범위와 안전 준비를 확인하고 실기 실행을 명시적으로 승인하기 전까지 로봇에 명령을 보내지 마세요. 기존 서비스 중단이나 재배포가 필요하면 영향과 복구 방법을 먼저 알리고 사용자와 조율하세요.

검증만 진행합니다. 임의의 코드 수정, 커밋, push, PR 생성, merge, 기존 작업 삭제·초기화는 하지 마세요. 문제가 발견되면 원본 상태에서 재현하고 수정 제안은 분리해 주세요. 별도 승인이 없으면 학습, 펌웨어 변경, 제어권 강제 전환도 진행하지 않습니다.

## 2. 이 브랜치가 만들어진 배경

- 영웅님은 BGF 미션을 SH5 장비에서 구현했습니다. 이 과정에는 Autonomy Studio 기능 개발, AI Worker 로컬 수정, 손가락·촉각 처리, 별도 GR00T 학습과 비전 튜닝이 섞여 있었습니다.
- 성우 매니저님이 기존 `ArmStateGate`에 TTG 조건을 추가한 부분을 우선 병합 대상으로 언급했습니다. 태형님은 회사 Cyclo를 개인 계정에 fork하고, 지금까지의 작업을 `feature-backup`에 보존한 뒤 TTG만 `feature-add-ttg`에서 정리하도록 요청했습니다. 비전 튜닝도 별도 공유 대상입니다.
- 영웅님이 정한 회사 반영 기준은 **SG2에서도 촉각 없이 쓸 수 있는 범용 기능**입니다. 그래서 표준 GR00T N1.7 배포 환경을 유지하고, TTG 학습 체크포인트를 읽는 부분과 BT·UI 연동을 Cyclo에 모았습니다.
- BGF_Final r180에서 실제로 쓰인 TTG Gate는 6개였습니다. 당시 SH5 모델은 `use_tactile=true`와 `use_ttg=true`를 함께 사용했습니다. BGF 지도, 도킹, 주행, SH5 동작, 비전 튜닝, 전체 미션 복원은 이번 시험 범위에서 제외합니다. 현장 모델과 XML을 SG2로 그대로 옮기지 마세요.

## 3. 비교할 소스와 실행 환경

2026-12-30에 GitHub에서 확인한 기준입니다. 장비의 폴더명이나 이미지 태그만으로 실행 버전을 판단하지 마세요.

| 역할 | 저장소와 브랜치 | 확인한 커밋 |
|---|---|---|
| 시험 대상 | [YWhero/cyclo_intelligence · feature-add-ttg](https://github.com/YWhero/cyclo_intelligence/tree/feature-add-ttg) | `d3ee6b9e5d1745803e3e4679381c2b5461ae7346` |
| 로봇 구동 | [ROBOTIS-GIT/ai_worker · main](https://github.com/ROBOTIS-GIT/ai_worker/tree/main) | `255571ba47e4527906af918660a6d3ab454ea5c6` |
| Cyclo 비교 기준 | [ROBOTIS-GIT/cyclo_intelligence · main](https://github.com/ROBOTIS-GIT/cyclo_intelligence/tree/main) | `350677812ab7d1eb7f2526991aa6463a063bee35` |
| 배포용 Isaac-GR00T | Cyclo의 `cyclo_brain/policy/groot/Isaac-GR00T` | `e81d02b5c561dfafd0556f2a4a602016e670920c` |

검토 기준에서 TTG 브랜치는 회사 Cyclo main보다 6커밋 앞서며 15개 파일이 변경됐습니다. 회사 main은 비교용이고 SG2에 띄울 Cyclo는 개인 포크의 TTG 브랜치입니다. [feature-backup](https://github.com/YWhero/cyclo_intelligence/tree/feature-backup)은 참고 자료입니다.

**세션 시작 시** 원격 브랜치가 이동했는지 다시 확인하세요. AI Worker는 시험 당일 공식 main의 실제 SHA를 기록합니다. TTG나 회사 main이 바뀌었으면 위 검토 기준과 차이를 적고 이전 검증 결과를 새 커밋에 그대로 적용하지 마세요. 기존 checkout에 변경이 있으면 보존하세요. 로컬 패치가 필요한 결과는 무수정 호환 성공으로 분류하지 않습니다.

각 저장소 루트에서 다음을 확인할 수 있습니다. 원격 주소에 포함된 인증 정보는 보고서에서 가리세요.

```bash
git rev-parse --show-toplevel
git status --short --branch
git rev-parse HEAD
git submodule status
git ls-remote https://github.com/YWhero/cyclo_intelligence.git refs/heads/feature-add-ttg
git ls-remote https://github.com/ROBOTIS-GIT/ai_worker.git refs/heads/main
git ls-remote https://github.com/ROBOTIS-GIT/cyclo_intelligence.git refs/heads/main
```

Docker를 쓴다면 실제 컨테이너 이름, 이미지 ID, 소스 마운트, 설치된 ROS 패키지 경로와 실행 프로세스를 대조하세요. 특히 **UI, Orchestrator/BT, 공통 Policy Runtime, GR00T Worker**가 모두 같은 시험 버전을 사용하는지 확인하세요. UI만 최신이거나 Worker가 이전 이미지면 결과가 달라집니다. 배포 방식은 [Cyclo Docker 가이드](https://github.com/YWhero/cyclo_intelligence/blob/d3ee6b9/docker/README.md)를 따르세요. 실행 전 현재 구성과 복구 지점을 기록합니다.

## 4. 구현 원리와 모델 준비 조건

TTG는 Time-to-Goal, 현재 관측에서 학습한 작업의 종료까지 남은 시간의 추정치입니다. 실제 파지 성공 여부는 작업 장면과 물체 상태로 별도 판정해야 합니다.

```text
SG2 RGB·관절·오도메트리·작업 지시
  → GR00T N1.7 PyTorch Worker → Action Chunk와 TTG 예측 프레임
  → 공통 ControlLoop가 현재 작업의 유효 Action Chunk를 수락
  → 남은 초 = frames / inference_hz
  → /groot/ttg  (std_msgs/msg/String 안의 JSON)
  → ArmStateGate(condition_mode="ttg") → SUCCESS → 다음 STOP 블록
```

- **기존 모델 A**는 SG2에서 정상 동작이 확인된 일반 GR00T 모델을 우선 사용합니다. TTG가 없어도 기존 추론·관절 Gate는 동작해야 합니다. 일반 모델로 TTG Gate를 실행하면 `supported=false`를 받고 실패하는 것이 기대 동작입니다.
- **TTG 모델 B**는 촉각 없이 SG2의 실제 입력·출력 순서에 맞게 TTG를 학습한 표준 N1.7 체크포인트여야 합니다. 현재 SG2 장비에 이 모델이 있는지는 확인되지 않았습니다. 모델명만 보고 판단하지 마세요.
- 모델 B의 `config.json`에서 `use_ttg=true`, 표준 스케일 1000, 촉각·별도 모델 확장 의존성 없음을 확인합니다. 단일 또는 분할 safetensors에서 `action_head.ttg_token`과 `action_head.ttg_decoder.{0,1}.{weight,bias}` 총 5개를 확인합니다. processor, 정규화 통계, 학습 FPS와 실제 학습 지시문도 필요합니다.
- 배포용 GR00T는 고정된 원본 서브모듈을 그대로 사용합니다. 표준 로더가 추가 텐서를 미사용으로 표시할 수 있으므로 Cyclo의 별도 로딩 성공과 실제 예측까지 확인하세요. 이번 시험은 `groot:n17`, `acceleration_mode="pytorch"` 기준입니다. TensorRT는 검증 범위 밖입니다.
- [공식 SG2 설정](https://github.com/YWhero/cyclo_intelligence/blob/d3ee6b9/shared/shared/robot_configs/ffw_sg2_rev1_config.yaml)과 서브모듈의 `examples/CYCLO/ffw_sg2_rev1/` 예제에서는 좌측 헤드와 양쪽 손목 RGB 3개를 사용합니다. 좌우 팔·그리퍼 8+8, 헤드 2, 리프트 1, 오도메트리 3으로 총 22차원이고 예제의 Action Horizon은 16입니다. 실제 모델의 입력 키, 관절 순서·단위, 손목 영상 회전, 베이스 속도 출력을 따로 대조하세요.
- `inference_hz`는 TTG 레이블의 학습 FPS와 일치시킵니다. `dataset_fps`는 이 설정값을 반영하므로 토픽만 봐서는 학습 FPS를 검증할 수 없습니다. 30 FPS일 때 120프레임은 4초입니다. `control_hz`나 실제 추론 호출 빈도로 나누지 않습니다.

**모델 B가 없으면** 일반 모델 회귀, UI·XML, 격리된 모의 Gate 검증까지 가능한 항목을 진행하세요. 사용자에게 필요한 체크포인트·학습 FPS·지시문을 구체적으로 요청하고, 실제 TTG 예측 및 실기 검증은 `미검증`으로 남기세요. 설정 플래그만 켜거나 임의 가중치·SH5 모델로 대체하지 마세요. 학습이 필요하면 [별도 표준 TTG 학습 자료](https://github.com/YWhero/robotis-training-repro-20261210/tree/feature-vision-ttg-latent-mi/standard_ttg)를 참고합니다. 학습 패치는 학습용 사본에만 적용합니다.

## 5. 이전 세션의 검증과 남은 문제

2026-12-29에 TTG 브랜치의 기존 테스트 721건이 통과했습니다. BT 103건, 공통 런타임 551건, GR00T 엔진 12건, UI·XML 24건, Robot Client 31건입니다. SG2 설정으로 합성 RGB·22차원 입력과 출력을 확인했고, 축소 Action Head에서 DiT와 AlternateVLDiT를 FP32·BF16으로 비교했을 때 학습 구현과 배포 구현의 행동 출력 최대 차이는 0이고 TTG가 일치했습니다. 모의 ROS 전달과 Gate 전환도 확인했습니다.

**실제 SG2용 3B 체크포인트, 실물 센서와 제어기, 공식 AI Worker main과의 종단 간 시험은 아직 수행하지 않았습니다.** 아래 항목은 추가 재현 시험에서 발견됐고 검토 기준 커밋에는 수정되지 않았습니다.

| 발견 사항 | 이번 세션에서 확인할 점 |
|---|---|
| 정상 TTG 수신 뒤 피드백이 끊기면 `timeout_sec=0`에서 계속 RUNNING | 실기에서는 양수의 전체 제한 시간과 독립적인 현장 중지 수단을 사용합니다. 단절 시험은 격리 환경에서만 합니다. |
| 디코더 출력 `-Inf`가 `clamp_min(0)`을 거쳐 0초로 바뀜 | 오프라인에서 유한성 검사 순서를 확인합니다. 비정상 값으로 Gate가 통과하면 결함입니다. |
| 최초 제한 3초, 첫 수신 3.01초, `hold_sec=0`에서 다음 tick 전에 SUCCESS 가능 | 모의 시계로 경계 조건을 확인합니다. |
| 모델·지시문 변경 시 유지 시간은 초기화되지만 진행 중인 세션과 직접 대조하지 않음 | 다른 작업의 값 또는 무효화 후 뒤늦게 도착한 과거 값으로 통과하지 않는지 격리 시험합니다. |
| `TTG` 또는 공백 포함 모드를 UI로 다시 저장하면 TTG 파라미터가 사라짐 | 정상 시험은 소문자 `ttg`로 진행하고 대소문자·공백 문제는 별도 기록합니다. |

기존 테스트 통과와 위 결함은 함께 보고합니다. 실제 제어망에 가짜 TTG·제어권·센서 메시지를 주입하거나 실물 동작 중 통신을 일부러 끊지 마세요.

## 6. 단계별 시험 순서

### A. 장비 점검과 무동작 확인

1. 실제 로봇이 SG2인지, 활성 설정이 `ffw_sg2_rev1`인지 확인합니다. 실행 중인 다른 미션, 추론, 원격 조작, 녹화, 중복 제어 주체가 있는지 먼저 살펴봅니다.
2. ROS 도메인, RMW·Zenoh 연결, 발행자와 구독자, 시계 동기화, 카메라·관절·오도메트리의 수신 주기와 최근성을 확인합니다. `/source`와 `/control/status`의 실제 제공 여부 및 현재 제어권을 확인하고, 제어 전환 보호 로직을 우회하지 마세요.
3. Autonomy Studio에서 기존 관절 Gate를 열고 저장·재로딩합니다. TTG 모드로 전환하면 TTG 전용 값이 표시되고, XML 재로딩 후에도 값이 보존되는지 확인합니다. 모드 미지정 기존 XML은 `joint_pose`로 동작해야 합니다.
4. 아래 명령은 해당 ROS 환경에서의 조회 예입니다. 토픽이 실제로 활성화되는 시점에 필요한 항목만 확인하세요. `/groot/ttg`는 첫 수락 결과가 생긴 뒤 발행자가 만들어질 수 있습니다.

```bash
ros2 topic list -t
ros2 service list -t
ros2 topic info /groot/ttg --verbose
ros2 topic echo /groot/ttg --once
ros2 topic echo /task/inference_status --once
ros2 topic echo /bt/status --once
ros2 topic echo /bt/active_nodes --once
```

단일 메시지는 연결 확인용입니다. 판정에는 Gate 전후의 연속 메시지와 시각이 필요합니다. `/bt/load_and_run`은 호출 즉시 트리를 실행하므로 XML 검사용으로 호출하지 마세요.

### B. 실제 센서와 시뮬레이션 추론

로봇 명령 출력이 차단된 환경에서 `inference_mode="simulation"`을 사용하고 `/task/inference_status`의 `status_known=true`, `publish_to_robot=false`와 실제 명령 경로를 확인하세요. 이 설정은 정책의 로봇 출력을 제어합니다. 별도 `JointControl`이나 주행 블록의 동작까지 차단한다고 가정하지 마세요.

1. 모델 A로 기존 추론, 관절 Gate, STOP을 확인합니다. 모델 A에 TTG Gate를 붙인 음성 시험에서는 `available=false, supported=false`, Gate FAILURE, 일시 정지 확인까지 기록합니다.
2. 모델 B로 [README의 Run the policy and gate 예제](https://github.com/YWhero/cyclo_intelligence/blob/d3ee6b9/README.md#run-the-policy-and-gate)를 사용합니다. 경로와 지시문, FPS는 현장 모델 기준으로 교체하세요. README의 `checkpoint-2000`과 영어 문장은 예시입니다.
3. 시험 트리는 `LOAD → RESUME → ArmStateGate(ttg) → STOP` 한 개의 Sequence로 제한합니다. 아래는 시뮬레이션용 설정 예입니다. SG2의 성공 임계값은 별도로 검증해야 합니다.

```xml
<ArmStateGate condition_mode="ttg" ttg_threshold_sec="1"
              start_delay_sec="0" hold_sec="0.5"
              feedback_timeout_sec="3" timeout_sec="60"/>
```

4. `/groot/ttg` JSON에서 `available`, `timestamp`, `sequence`, `model_path`, `instruction`, `frames`, `dataset_fps`, `seconds`를 기록합니다. 유효 예측의 초 환산, 연속성, 모델·지시문 일치를 확인합니다. TTG 발행은 수락한 Action Chunk 기준입니다.
5. 지연 종료 후 임계값 **이하**의 새 예측이 유지 시간 이상 이어져야 SUCCESS입니다. 예를 들어 0.5초 유지라면 첫 적격 샘플과 마지막 적격 샘플의 시각 차이가 0.5초 이상이어야 합니다. 같은 메시지를 기다리는 것만으로 통과하면 안 됩니다. 높은 예측·무효값·시퀀스 누락 시 유지가 초기화되는지 봅니다.
6. 실물이 움직이지 않아 관측 장면이 그대로라면 TTG가 줄지 않을 수 있습니다. 이때는 실제 예측 전달, 시간 초과 처리, 격리된 기록 재생을 통한 성공 전환을 구분해 보고합니다. 통과시키려고 실기 임계값을 임의로 높이지 마세요.

### C. 현장 승인 후 제한된 실물 동작

**중요 — 현재 BT의 [SendCommand LOAD](https://github.com/YWhero/cyclo_intelligence/blob/d3ee6b9/orchestrator/orchestrator/bt/actions/send_command.py#L74-L108)는 내부적으로 START_INFERENCE 후 STOP_INFERENCE를 보냅니다. 로봇 모드에서는 LOAD부터 움직일 가능성이 있습니다.** 현장 백업의 독립 LOAD 기능은 이 브랜치에 없습니다. RESUME은 로드한 출력 모드를 이어받습니다.

- 작업자에게 모델, 지시문, 시작 자세, 예상 동작·종료 조건, 베이스 이동 가능성, 제한 시간, 중지 방법을 먼저 설명합니다. 현장 담당자가 비상정지 수단을 확보하고 작업 반경과 제어권을 확인한 뒤 **로봇 모드 LOAD 전**에 승인받습니다. 출력 경로, 작업 적합성, 정지 수단 중 하나라도 불확실하면 실기 단계는 보류합니다.
- 검증된 SG2 작업 한 종류로 한 회씩 진행합니다. 첫 시험은 반복·주행·후속 조작 없이 마지막 블록을 STOP으로 둡니다. 모델이 직접 베이스 속도를 출력할 수도 있으므로 이동 범위를 별도로 확인하세요. 양수의 전체 제한 시간은 지연과 유지 시간의 합보다 길고 현장에서 승인된 동작 시간 이내여야 합니다.
- 실제 작업 완료 기준을 먼저 정합니다. 예를 들어 지정 위치에 물체가 놓이고 그리퍼가 해제된 시점을 기록합니다. 이 시각과 첫 저예측, Gate SUCCESS, STOP 요청, PAUSED 확인, 실제 정지 시각을 비교합니다.
- 이상 동작·조기 통과·통신 이상·제어권 충돌·정지 미확인이 생기면 즉시 현장 정지 절차를 따르고 다음 회차를 중단합니다. BT 실패 시 후속 STOP은 건너뛰고 Gate가 비동기 정지 요청을 한 번 보냅니다. 서비스 불가나 요청 실패가 가능하므로 **BT 종료만으로 정지 성공을 판정하지 마세요.** 추론 상태, 새 동작 명령 중단, 실제 팔·그리퍼·베이스 정지까지 확인합니다.
- 첫 회가 안전하게 끝난 뒤 승인 범위 안에서만 반복성과 재시작을 확인합니다. 종료 후 실물 정지와 잔여 세션을 확인하고, 승인받아 변경한 환경은 합의한 상태로 복구합니다.

## 7. 영웅님에게 반환할 결과

각 항목을 **통과 / 실패 / 미검증**으로 구분하고, 시뮬레이션·모의 시험·실물 시험의 근거를 섞지 마세요. 한 번 성공했다면 실제 시도 횟수도 함께 적어 주세요.

| 판정 항목 | 남길 근거 |
|---|---|
| 두 브랜치의 무수정 호환성 | 실제 SHA, 로컬 변경, 컨테이너 이미지·마운트, 추가 패치 필요 여부 |
| SG2 기존 기능 회귀 | 일반 모델과 관절·그리퍼 Gate, STOP 결과 |
| TTG 모델 호환성 | 체크포인트 식별자, 촉각 미사용, 입력·출력, FPS 근거, 로드 로그 |
| 실시간 TTG와 BT | 대표 JSON 시계열, 사용 XML, 임계값·유지 시간 계산, Gate와 정지 시각 |
| 실제 작업 성능 | 작업별 성공/시도 수, 조기 통과·미통과·시간 초과, 정지 확인 |
| 실패 대응과 복구 | 재현 절차, 예상/실제 결과, 오류 로그, 남은 위험과 복구 상태 |

마지막에 **① AI Worker main과의 호환 여부 ② TTG 자체의 기술적 동작 여부 ③ SG2 실제 작업 성공 여부 ④ 회사 main 병합 전 필요한 보완**을 각각 한 줄로 결론 내 주세요. SG2용 모델 부재나 현장 승인 대기로 확인하지 못한 항목은 필요한 입력과 함께 명시합니다. 인증 토큰, 개인 키, 내부 장비 주소는 결과물에서 제외하세요.

### 문제 발생 시 확인할 Cyclo 경로

- 체크포인트 로딩과 출력 검증 — `cyclo_brain/policy/groot/runtime/inference_engine.py`
- Worker 응답 전달 — `cyclo_brain/policy/common/runtime/engine_process/worker.py`의 GET_ACTION `capabilities_json`
- 초 환산·발행 — `cyclo_brain/policy/common/runtime/main_runtime/control_loop.py`, `main.py`
- 조건 판정·정지 요청 — `orchestrator/orchestrator/bt/actions/arm_state_gate.py`, `send_command.py`, `orchestrator/orchestrator/bt/bt_node.py`
- 편집 및 저장 — `orchestrator/ui/src/components/bt/BTParamPanel.js`, `constants/btNodeCatalogFallback.js`, `utils/btXmlSerializer.js` (뒤 두 경로도 같은 `orchestrator/ui/src/` 기준)
