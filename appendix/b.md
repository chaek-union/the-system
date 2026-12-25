# 부록 B. 견본 사용법

## 필요해지는 때와 묶음

견본은 책 저장소의 `templates/`에 있다. 견본마다 복사할 위치, 사람이 채울 칸과 설명한 장은 [견본 목록](../templates/README.md) 한 곳에만 적는다. 에이전트도 그 목록을 읽고 일한다. 견본은 마흔 개가 넘으므로 아래 표의 때가 왔을 때 해당 묶음만 복사한다. 견본 파일은 `templates/ko/` 아래에 있고 점검 스크립트는 `templates/checks/`에 있다. 처음에는 첫날 묶음 다섯 개만 복사하고 실제로 다음 단계가 필요해질 때마다 한 묶음씩 더한다. 복사한 뒤에는 꺾쇠 괄호 안의 표시를 연구실의 실제 경로와 규칙으로 바꾸어 적는다. 견본을 모두 채운 모습은 [가상의 신경면역학 연구실](../examples/neuroimmune-lab/README.md)에 있다.

| 때 | 복사할 묶음 | 폴더 | 설명 |
|---|---|---|---|
| 첫날 | 진입 파일, 규칙 색인, 파일의 위치, 승인, 온톨로지 | `entry.md`, `rules/`, `ontology/` | [2장](../chapters/chapter2.md), [3장](../chapters/chapter3.md), [4장](../chapters/chapter4.md) |
| 일이 끝났는지 다시 묻게 될 때 | 사실과 확인, 작업 기록 | `rules/` | [5장](../chapters/chapter5.md) |
| 같은 일을 세 번째 설명할 때 | 루프 선택 표, 루프 하나, 완료 확인 | `loops/` | [6장](../chapters/chapter6.md), [7장](../chapters/chapter7.md) |
| 다른 세션이나 사람에게 맡길 때 | 지시서, 검토 지시서, 인계 | `delegation/` | [8장](../chapters/chapter8.md) |
| 같은 잘못을 두 번 볼 때 | 규칙 접수함 | `rules/` | [9장](../chapters/chapter9.md) |
| 새 연구를 시작할 때 | 질문, 분석이나 실험의 설계안, 멈춤 보고 | `design/` | [10장](../chapters/chapter10.md), [11장](../chapters/chapter11.md), [12장](../chapters/chapter12.md) |
| 원고의 첫 섹션을 쓸 때 | 설계도의 색인, 섹션, 그림, 상태 | `blueprint/`, `ontology/` | [13장](../chapters/chapter13.md), [14장](../chapters/chapter14.md) |
| 과제를 신청하거나 수행할 때 | 설정, 요구 사항, 목표별 근거, 제출 기록 | `grants/` | [15장](../chapters/chapter15.md) |
| 발표를 준비할 때 | 발표 설계안, 글과 발표 자료의 규칙 | `slides/`, `rules/` | [16장](../chapters/chapter16.md) |
| 새 구성원이 올 때 | 가설 한 장, 모듈, 적히는 것 | `design/`, `modules/`, `adoption/` | [17장](../chapters/chapter17.md) |
| 연구실 자료를 공개 교과서로 묶을 때 | 교과서 설계안, 장 계획서 | `textbook/` | [18장](../chapters/chapter18.md) |
| 두 사람이 같은 규칙을 쓸 때 | 세 층, 고치는 법, 낱말 제안 | `adoption/`, `ontology/` | [19장](../chapters/chapter19.md) |
| 한 달이 지날 때 | 도입 단계, 매달 점검 | `adoption/` | [20장](../chapters/chapter20.md) |

## 첫 요청

책의 저장소를 내려받고 그 폴더에서 에이전트를 연다. 저장소를 내려받지 않으려면 견본 목록의 주소를 요청에 함께 적는다. 처음에는 첫째 요청으로 첫날의 다섯 개만 부탁한다. 에이전트는 규칙 저장소를 둘 경로, 쓰는 도구, 파일의 위치 다섯 개와 뜻이 어긋났던 낱말을 물을 것이다. 정하지 못한 칸은 비워 두라고 답해도 된다. 다 만든 뒤에는 새 대화에서 견본 목록의 확인하는 물음을 묻는다. 견본 하나만 더할 때는 둘째 요청처럼 지금 생긴 일을 말한다. 에이전트가 맞는 견본을 고르고 색인에 행을 더한다.

```text
이 책의 AGENTS.md와 templates/README.md를 읽어 줘.
첫날에 쓰는 다섯 개로 우리 규칙 저장소를 만들려고 해.
파일을 만들기 전에 나에게 물을 것을 한 번에 물어봐.
이미 있는 파일은 덮어쓰지 말고 다른 곳을 나란히 보여 줘.
내가 답하지 않은 칸은 비워 두고 목록으로 알려 줘.
다 만들면 새 대화에서 물어볼 말 세 개를 알려 줘. 시험은 내가 할게.
```

```text
같은 분석 결과를 세 번째 확인하고 있어.
templates/README.md에서 맞는 견본을 골라 이유와 함께 알려 줘.
내가 고르면 규칙 저장소에 복사하고 rules/index.md에 행을 더해 줘.
```
