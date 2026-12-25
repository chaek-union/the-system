# 부록 C. 기계가 읽는 명세

## 명세를 더하는 때

사람이 루프를 열고 한 단계씩 하는 동안에는 Markdown 문서 하나로 충분하고 작은 연구실은 이 부록 없이 지내도 된다. 루프가 많아져 손으로 맞추기 어렵거나 정해진 시각에 저절로 시작하는 루프가 생기면 프로그램이 읽을 명세가 필요해진다. 프로그램은 몇 번째 단계에서 승인을 기다려야 하는지 정해진 칸에서 읽어야 한다. 그래서 단계의 순서와 승인을 담은 JSON 파일을 문서 옆에 하나 둔다. 이때부터 같은 사실이 두 곳에 있게 된다. 문서에 확인 단계를 더하고 명세에는 넣지 않으면 밤에 도는 작업은 그 단계를 건너뛴다. 사람은 문서를 읽고 확인했다고 믿는다. 명세에는 프로그램이 쓸 값만 옮기고 왜 그렇게 하는지와 판단하는 기준은 문서에만 둔다. 두 파일은 같은 커밋에서 고치고 커밋하기 전에 스크립트로 견준다.

<!-- file: examples/neuroimmune-lab/lab-rules/loops/data-intake.json -->

```json
{
  "id": "data-intake",
  "document": "data-intake.md",
  "starts_when": "서열 파일이 `~/Shared/incoming/<받은 날짜>/`에 놓였다",
  "steps": [
    {"name": "도착 기록", "approval": "없음"},
    {"name": "점검", "approval": "없음"},
    {"name": "원자료 보관", "approval": "없음"},
    {"name": "문제 알림", "approval": "발송 승인"},
    {"name": "마감", "approval": "없음"}
  ],
  "done_when":
  "점검을 통과한 파일이 원자료 위치에 있고 통과하지 못한 파일마다 다음 행동이 정해졌다"
}
```

<!-- /file -->

예시 파일: [examples/neuroimmune-lab/lab-rules/loops/data-intake.json](../examples/neuroimmune-lab/lab-rules/loops/data-intake.json), 빈 견본: [templates/ko/loops/loop-spec.json](../templates/ko/loops/loop-spec.json)

## 문서와 명세의 대조

신경면역학 연구실은 [자료 접수 루프](../examples/neuroimmune-lab/lab-rules/loops/data-intake.md) 하나만 시험 삼아 명세로 적었다. 정기 작업은 아직 켜지 않았으므로 이 명세를 읽는 프로그램도 없다. 점검 스크립트 [check_loop_spec.py](../templates/checks/check_loop_spec.py)는 명세마다 문서를 열어 시작하는 사건, 끝난 상태, 단계의 수와 순서, 승인을 견준다. 루프 선택 표에 그 루프가 있는지도 본다. 아래의 출력은 문서에서 넷째 단계의 승인을 `없음`으로 바꾸고 실행한 결과다. 어느 쪽이 맞는지는 사람이 문서와 커밋 메시지를 읽고 정한 뒤 두 파일을 함께 고친다. 이 출력에서는 문서를 따르면 서열 분석실에 보낼 메일이 승인 없이 나가므로 문서를 되돌린다. 스크립트의 통과는 두 파일의 내용이 일치함을 확인해 주며 그 루프를 실제로 실행했는지와 효과는 [7장](../chapters/chapter7.md)의 완료 확인과 작업 기록에서 판단한다.

```text
$ python3 tools/check_loop_spec.py loops
data-intake.json: 1
  4단계의 승인이 다르다: 명세 발송 승인, 문서 없음
```

명세가 많은 연구실에서는 명세 파일에서 문서의 단계 표를 자동으로 생성하기도 한다. 그때는 만든 표에 손으로 고치지 말라는 줄을 적는다. 승인 칸의 값은 문서와 같은 말로 쓴다. 명세의 칸에는 프로그램이 실제로 읽는 항목만 둔다. 읽는 프로그램이 없는 칸은 한 달 뒤에 틀린 값이 되어도 아무도 알지 못한다. 명세를 새로 더할 때는 어떤 스크립트가 그 파일을 읽는지 함께 적어 두어야 유지 비용을 줄일 수 있다. 루프의 단계가 바뀔 때마다 문서와 명세와 점검 출력을 한 커밋에 묶어 기록한다. 정기 작업을 끄면 연결된 명세의 상태도 함께 갱신한다.
