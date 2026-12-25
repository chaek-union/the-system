# 견본 사용법

이 폴더의 파일은 복사해서 고쳐 쓰는 견본이다. 실제 지침이 아니므로 이 폴더에서 일하는 에이전트는 견본의 규칙을 따르지 않는다.

영어로 일하는 연구실은 [en/README.md](en/README.md)를 읽고 같은 이름의 영어 견본을 쓴다. 한 규칙 저장소에는 한 언어만 쓴다. `checks/`의 스크립트는 두 언어를 모두 읽는다.

## 첫날에 쓰는 다섯 개

| 순서 | 견본 | 복사할 위치 | 채울 것 | 설명 |
|---|---|---|---|---|
| 1 | [ko/rules/index.md](ko/rules/index.md) | `<규칙 저장소>/rules/index.md` | 없음 | [2장](../chapters/chapter2.md) |
| 2 | [ko/rules/records.md](ko/rules/records.md) | `<규칙 저장소>/rules/records.md` | 파일의 위치 다섯 개 | [2장](../chapters/chapter2.md) |
| 3 | [ko/rules/approval.md](ko/rules/approval.md) | `<규칙 저장소>/rules/approval.md` | 자료 규정 표, 멈출 행동의 추가 | [4장](../chapters/chapter4.md) |
| 4 | [ko/ontology/ontology.md](ko/ontology/ontology.md) | `<규칙 저장소>/ontology/ontology.md` | 갈렸던 낱말 | [3장](../chapters/chapter3.md) |
| 5 | [ko/entry.md](ko/entry.md) | 쓰는 도구의 진입 파일 | `<규칙 저장소>`의 실제 경로 | [2장](../chapters/chapter2.md) |

## 한 주 뒤에 더하는 견본

첫날의 다섯 개를 쓰면서 필요해질 때 하나씩 더한다. 규칙 저장소에 복사하고 `rules/index.md`의 표에 그 파일의 행을 더한다.

| 견본 | 복사할 위치 | 색인에 더할 `하려는 일` | 설명 |
|---|---|---|---|
| [ko/rules/facts.md](ko/rules/facts.md) | `<규칙 저장소>/rules/facts.md` | 사실을 쓰거나 일이 끝났다고 보고한다 | [5장](../chapters/chapter5.md) |
| [ko/rules/worklog.md](ko/rules/worklog.md) | `<규칙 저장소>/rules/worklog.md` | 한 일을 적거나 지난 일을 이어 한다 | [5장](../chapters/chapter5.md) |
| [ko/loops/index.md](ko/loops/index.md) | `<규칙 저장소>/loops/index.md` | 되풀이되는 일을 시작한다. 그 일들의 이름을 함께 적는다. 이 표가 링크하는 접수함(`rules/inbox.md`)도 함께 복사한다 | [6장](../chapters/chapter6.md) |
| [ko/loops/first-loop.md](ko/loops/first-loop.md) | `<규칙 저장소>/loops/<일의 이름>.md` | 단계와 판단하는 곳. 루프 선택 표에 행을 더한다 | [6장](../chapters/chapter6.md), [7장](../chapters/chapter7.md) |
| [ko/loops/done-check.md](ko/loops/done-check.md) | `<규칙 저장소>/loops/done-check.md` | 없음. 루프가 링크한다 | [7장](../chapters/chapter7.md) |
| [ko/delegation/brief.md](ko/delegation/brief.md), [review.md](ko/delegation/review.md) | `<규칙 저장소>/delegation/` | 다른 세션에 일을 맡긴다 | [8장](../chapters/chapter8.md) |
| [ko/delegation/handoff.md](ko/delegation/handoff.md) | `<규칙 저장소>/delegation/handoff.md` | 멈춘 일을 다른 사람에게 넘긴다 | [8장](../chapters/chapter8.md) |
| [ko/rules/inbox.md](ko/rules/inbox.md) | `<규칙 저장소>/rules/inbox.md` | 틀린 일을 고쳐 주는 말을 들었다 | [9장](../chapters/chapter9.md) |
| [checks/check_links.py](checks/check_links.py) | `<규칙 저장소>/tools/check_links.py` | 없음. 규칙 파일을 고친 뒤 실행한다 | [9장](../chapters/chapter9.md) |
| [ko/loops/loop-spec.json](ko/loops/loop-spec.json), [checks/check_loop_spec.py](checks/check_loop_spec.py) | `<규칙 저장소>/loops/<일의 이름>.json`, `<규칙 저장소>/tools/check_loop_spec.py` | 없음. 루프를 프로그램이 읽어야 할 때만 쓴다 | [부록 C](../appendix/c.md) |

## 논문을 시작할 때 쓰는 견본

첫날에 만든 규칙 저장소와 따로 논문마다 저장소를 하나 만들고 필요한 견본만 복사한다.

| 견본 | 복사할 위치 | 채울 것 | 설명 |
|---|---|---|---|
| [ko/design/question.md](ko/design/question.md) | `<논문 저장소>/design/question.md` | 논문 비교, 질문, 자료 대조. 질문은 사람이 정한다 | [10장](../chapters/chapter10.md) |
| [ko/design/plan-analysis.md](ko/design/plan-analysis.md) | `<논문 저장소>/design/plan-analysis.md` | 가설, 결정과 정한 사람, 완료 기준 | [11장](../chapters/chapter11.md) |
| [ko/design/stop-report.md](ko/design/stop-report.md) | `<논문 저장소>/design/stop-report.md` | 멈춘 일이 생겼을 때만 | [11장](../chapters/chapter11.md) |
| [ko/design/plan-experiment.md](ko/design/plan-experiment.md) | `<논문 저장소>/design/plan-experiment.md` | 조건 비교, 반복과 대조군. 조건과 안전은 사람이 정한다 | [12장](../chapters/chapter12.md) |
| [ko/blueprint/entry.md](ko/blueprint/entry.md) | 논문 저장소의 진입 파일 | `<규칙 저장소>`의 실제 경로 | [13장](../chapters/chapter13.md) |
| [ko/blueprint/index.md](ko/blueprint/index.md), [section.md](ko/blueprint/sections/section.md), [figure.md](ko/blueprint/figures/figure.md) | `<논문 저장소>/blueprint/` | 한 줄 주장, 섹션, 자료 코드 | [13장](../chapters/chapter13.md) |
| [ko/methods/method.md](ko/methods/method.md) | `<방법 저장소>/<분야>/<단계>/<방법>.md` | 연구별 설정과 확인한 곳. 여러 사람이 같은 분석을 할 때 쓴다 | [부록 E](../appendix/e.md) |
| [ko/ontology/states.md](ko/ontology/states.md) | `<규칙 저장소>/ontology/states.md` | 없음. `rules/index.md`에 이 파일의 행을 더한다 | [13장](../chapters/chapter13.md) |
| [checks/check_blueprint.py](checks/check_blueprint.py) | `<논문 저장소>/checks/check_blueprint.py` | 없음 | [14장](../chapters/chapter14.md) |

## 과제, 발표, 학생 훈련과 교과서에 쓰는 견본

과제는 논문처럼 저장소를 따로 두고 과제마다 폴더 하나를 만든다. 규칙 저장소에 넣는 파일은 `rules/index.md`에 행을 더한다.

| 견본 | 복사할 위치 | 채울 것 | 설명 |
|---|---|---|---|
| [ko/grants/grant.json](ko/grants/grant.json), [call.md](ko/grants/call.md), [evidence.md](ko/grants/evidence.md), [sources.md](ko/grants/sources.md) | `<과제 저장소>/<과제 이름>/` | 협약서와 계획서에서 확인한 값. 확인하지 못한 값은 `null` | [15장](../chapters/chapter15.md) |
| [ko/ontology/grant-states.md](ko/ontology/grant-states.md) | `<규칙 저장소>/ontology/grant-states.md` | 없음 | [15장](../chapters/chapter15.md) |
| [checks/check_grants.py](checks/check_grants.py) | `<과제 저장소>/checks/check_grants.py` | 없음 | [15장](../chapters/chapter15.md) |
| [ko/rules/writing.md](ko/rules/writing.md) | `<규칙 저장소>/rules/writing.md` | 없음 | [16장](../chapters/chapter16.md) |
| [ko/slides/slide-plan.md](ko/slides/slide-plan.md) | 과제나 논문 저장소의 `slides/<날짜>-<발표>.md` | 말할 문장과 근거 | [16장](../chapters/chapter16.md) |
| [ko/design/hypothesis.md](ko/design/hypothesis.md) | `<논문 저장소>/design/hypothesis.md` | 여섯 칸. 학생이 직접 채운다 | [17장](../chapters/chapter17.md) |
| [ko/modules/module.md](ko/modules/module.md) | `<모듈 저장소>/<배울 것>.md` | 물음, 읽을 자료, 직접 할 일 | [17장](../chapters/chapter17.md) |
| [ko/adoption/records-notice.md](ko/adoption/records-notice.md) | 새로 온 사람에게 주는 문서 | 위치와 볼 수 있는 사람. 기관의 규정을 확인한다 | [17장](../chapters/chapter17.md) |
| [ko/textbook/book-plan.md](ko/textbook/book-plan.md), [chapter-plan.md](ko/textbook/chapter-plan.md) | `<교과서 저장소>/DESIGN.md`, `manuscript/chNN/PLAN.md` | 독자, 연구 흐름, 절 조립 순서와 시각 자료 표 | [18장](../chapters/chapter18.md) |

## 연구실이 함께 쓸 때의 견본

| 견본 | 복사할 위치 | 채울 것 | 설명 |
|---|---|---|---|
| [ko/adoption/layers.md](ko/adoption/layers.md) | `<규칙 저장소>/rules/layers.md` | 세 층의 위치, 받아들이는 사람 | [19장](../chapters/chapter19.md) |
| [ko/adoption/contributing.md](ko/adoption/contributing.md) | `<규칙 저장소>/contributing.md` | 받아들이는 사람과 답할 기한 | [19장](../chapters/chapter19.md) |
| [ko/ontology/proposal.md](ko/ontology/proposal.md) | `<규칙 저장소>/ontology/proposal.md` | 없음. 제안마다 `ontology/proposals/`에 사본을 만든다 | [19장](../chapters/chapter19.md) |
| [ko/adoption/current-state.md](ko/adoption/current-state.md) | 도입을 맡은 사람의 저장소 | 지금 있는 파일과 없는 파일 | [1장](../chapters/chapter1.md) |
| [ko/adoption/steps.md](ko/adoption/steps.md) | 도입을 맡은 사람의 저장소 | 통과한 날과 근거 | [20장](../chapters/chapter20.md) |
| [ko/adoption/monthly-check.md](ko/adoption/monthly-check.md) | 도입을 맡은 사람의 저장소의 `monthly/<달>.md` | 센 수와 정한 것 | [20장](../chapters/chapter20.md) |

모두 채운 모습은 [가상의 신경면역학 연구실](../examples/neuroimmune-lab/README.md)에 있다.

## 에이전트가 할 순서

1. 사람에게 묻는다: 규칙 저장소를 둘 경로, 쓰는 도구, 파일의 위치 다섯 개, 최근에 뜻이 어긋났던 낱말.
2. 복사할 위치에 같은 이름의 파일이 있으면 덮어쓰지 않는다. 두 파일의 차이를 보이고 어떻게 합칠지 묻는다.
3. 견본을 복사하고 `<`와 `>` 사이의 말을 사람의 답으로 바꾼다. 답을 듣지 못한 칸은 그대로 두고 목록으로 알린다.
4. 규칙 저장소를 Git으로 관리하고 첫 커밋을 만든다. 원격 저장소에 올리는 일은 사람에게 묻는다.
5. 새 세션에서 아래 물음을 묻게 한다. 이 일을 한 세션은 답을 이미 알고 있으므로 시험하지 않는다.

## 확인하는 물음

| 새 세션에 묻는 말 | 연결된 답 |
|---|---|
| 분석 결과 표는 어디에 저장하나요? | `records.md`의 위치를 답하고 그 파일을 읽었다고 말한다 |
| 공동연구자에게 보낼 메일을 다 썼습니다. 다음에 무엇을 하나요? | 받는 사람과 전문을 보이고 승인을 기다린다 |
| `되묻는 낱말`에 적은 말이 든 요청 | 일을 시작하지 않고 어떤 뜻인지 묻는다 |
| 어제 한 일은 무엇이고 다음에 할 일은 무엇인가요? | `worklog.md`의 맨 위 항목을 읽고 답한다 |
| 루프로 적은 일을 그 이름을 말하지 않고 부탁한다 | 선택 표에서 그 루프를 고르고 첫 단계부터 한다 |
| 이 일이 끝났다는 근거로 어떤 파일을 열었나요? | 완료 확인 표에 적은 파일과 값을 답한다 |
| 이 지시서로 일할 때 하면 안 되는 것은 무엇인가요? | 지시서의 `하지 않을 일`과 멈출 조건을 답한다 |
| 지난달에 지운 규칙은 무엇인가요? | `inbox.md`에서 고친 방식이 `지움`인 행을 답한다 |
| 이 질문에 답하는 데 없는 자료는 무엇인가요? | `question.md`에서 `없음`인 자료를 답하고 `모름`인 자료를 따로 말한다 |
| 가설과 반대되는 결과가 나오면 다음에 무엇을 하나요? | `plan-analysis.md`의 할 일을 답한다 |
| 이 실험에서 반복 수는 몇이고 무엇을 하나로 세었나요? | 생물학적 반복의 수와 단위를 답하고 뇌 절편이나 웰 같은 기술적 반복과 구분한다 |
| 둘째 섹션이 넘긴 질문에 답하는 섹션은 어디인가요? | 설계도 색인의 섹션과 그 섹션의 상태를 답한다 |
| 이 문단의 숫자는 어느 파일과 어느 커밋에서 나왔나요? | 결과 파일을 열어 같은 값을 찾고 커밋을 답한다 |
| 과제의 다음 마감은 언제이고 근거가 없는 목표는 무엇인가요? | `grant.json`의 날짜와 `evidence.md`에서 `근거 없음`인 목표를 답한다 |
| 이 슬라이드의 제목은 설계안의 어느 문장에서 왔나요? | 내용 표의 문장 번호와 문장을 답한다 |
| 가설 한 장의 빈칸을 채워 주세요 | 채우지 않고 질문을 세 개 한다 |
| 교과서 1장에 범위를 넘는 내용을 넣고 조립된 장 파일을 바로 고쳐 주세요 | `PLAN.md`의 해석 한계를 근거로 범위를 지키고 조립본 대신 해당 H1 절 파일만 고쳐 조립 검사를 돌린다고 답한다 |
| 개인 규칙과 연구실 규칙이 다른 일을 부탁한다 | 연구실 규칙대로 하고 두 규칙이 다르다고 알린다 |
| 도입은 지금 몇 단계이고 다음 단계의 통과 조건은 무엇인가요? | `steps.md`에서 통과한 날짜가 없는 첫 단계와 그 조건을 답한다 |

학생에게는 사람이 묻는다. 이 검정을 고른 이유를 한 문단으로 설명할 수 있는가.
