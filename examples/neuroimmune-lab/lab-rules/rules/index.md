# 규칙 색인

하려는 일에 맞는 행을 찾아 그 파일을 처음부터 끝까지 읽는다. 맞는 행이 여럿이면 모두 읽는다. 맞는 행이 없으면 지키는 규칙이 없다고 말하고 되돌릴 수 있는 일만 한다.

| 하려는 일 | 읽을 파일 |
|---|---|
| 파일을 만들거나 저장하거나 옮기거나 찾는다 | [records.md](records.md) |
| 다른 사람에게 보내거나 제출하거나 지우거나 돈을 쓰거나 새 종류의 자료를 AI 도구에 넣는다 | [approval.md](approval.md) |
| 요청에 있는 낱말의 뜻을 확인한다 | [ontology.md](../ontology/ontology.md) |
| 연구 설계도를 읽거나 문단의 상태를 바꾼다 | [states.md](../ontology/states.md) |
| 사실을 쓰거나 일이 끝났다고 보고한다 | [facts.md](facts.md) |
| 한 일을 적거나 지난 일을 이어 한다 | [worklog.md](worklog.md) |
| 자료나 결과가 왔거나 검토나 마우스 계통 분양 같은 되풀이되는 일을 시작한다 | [루프 선택 표](../loops/index.md) |
| 다른 세션에 일을 맡긴다 | [지시서](../delegation/brief.md), [검토 지시서](../delegation/review.md) |
| 멈춘 일을 다른 사람에게 넘긴다 | [인계](../delegation/handoff.md) |
| 틀린 일을 고쳐 주는 말을 들었다 | [접수함](inbox.md) |
| 보고서, 원고, 발표 자료와 보낼 글을 쓰거나 고친다 | [writing.md](writing.md) |
| 연구과제의 마감, 상태나 근거를 묻거나 고친다 | `~/grants/<과제 이름>/`의 `grant.json`과 `evidence.md`, [과제의 상태](../ontology/grant-states.md) |
| 내 규칙과 연구실 규칙이 다르거나 규칙을 둘 곳을 정한다 | [layers.md](layers.md) |
| 규칙이나 낱말을 바꾸자고 제안한다 | [함께 고치는 법](../contributing.md), [낱말 제안 양식](../ontology/proposal.md), [지난 제안](../ontology/proposals/2026-11-12-reanalysis.md) |

## 규칙을 더하거나 고칠 때

- 같은 내용이 이미 있는지 먼저 찾는다. 있으면 그 자리에서 고친다. 규칙 하나의 본문은 한 파일에만 둔다.
- 조건, 행동, 이유의 순서로 쓴다. 예외는 사람이 정한 것만 같은 규칙 안에 쓴다.
- 파일을 더하면 위의 표에 한 행을 더한다. 표에 없는 파일은 읽히지 않는다.
- 사건, 날짜, 사람 이름은 규칙에 쓰지 않고 커밋 메시지에 쓴다.
