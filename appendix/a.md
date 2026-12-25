# 부록 A. 도구별 진입 파일

## 진입 파일의 이름과 위치

규칙의 본문은 규칙 저장소 한 곳에 두고 도구가 정한 위치에는 진입 파일로 가는 링크만 둔다([2장](../chapters/chapter2.md)). 아래의 이름, 위치와 명령은 2026-12-22에 각 도구의 공식 문서에서 확인했다. 도구가 바뀌면 먼저 달라지는 내용이므로 쓰기 전에 문서의 링크를 연다. 표에 없는 도구는 [AGENTS.md](https://agents.md/)의 지원 목록에서 찾는다. Claude Code는 `AGENTS.md`를 2.1.277판부터 스스로 읽는다. 그보다 오래된 판에서는 `CLAUDE.md`에 `@AGENTS.md`라고 한 줄을 적는다. Codex는 한 폴더에 `AGENTS.override.md`가 있으면 그 파일을 읽고 같은 폴더의 `AGENTS.md`는 건너뛴다. 대부분의 도구는 대화를 시작할 때 진입 파일을 읽으므로 파일을 고친 뒤에는 새 대화에서 확인한다.

| 도구 | 내 컴퓨터의 모든 작업 | 저장소 하나 | 하위 폴더의 파일을 읽는 때 | 읽었는지 보는 방법 |
|---|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/memory) | `~/.claude/CLAUDE.md` | `CLAUDE.md`. 작업 폴더와 위쪽 폴더에 없으면 `AGENTS.md` | 그 폴더의 파일을 다룰 때 | `/context all` |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | `~/.codex/AGENTS.md` | `AGENTS.md`. 저장소의 맨 위부터 작업 폴더까지 이어 읽는다 | 그 폴더에서 시작할 때 | 읽은 지침을 말해 달라고 한다 |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | `~/.gemini/GEMINI.md` | `GEMINI.md`. 설정으로 `AGENTS.md`도 읽는다 | 그 폴더의 파일을 다룰 때 | `/memory show` |
| [Kiro](https://kiro.dev/docs/steering/) | `~/.kiro/steering/`의 파일 | `AGENTS.md`와 `.kiro/steering/`의 파일 | `AGENTS.md`를 다른 지침과 함께 읽는다 | 규칙 색인이 어디 있는지 묻는다 |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) | 확인하지 않았다 | `.github/copilot-instructions.md`와 `AGENTS.md` | 가장 가까운 `AGENTS.md`를 앞세운다 | 확인하지 않았다 |

## 연결하는 명령

규칙 저장소의 `entry.md`를 원본으로 두고 첫 코드 블록에서 쓰는 도구의 줄만 실행한다. 이미 같은 이름의 파일이 있으면 `File exists`라고 나오고 기존 파일이 유지된다. 그때는 원래 파일의 문장을 규칙 저장소로 옮긴 뒤 다시 연결한다. 논문이나 과제의 저장소에는 `AGENTS.md` 하나만 쓴다. Claude Code의 오래된 판을 쓰는 구성원이 있으면 둘째 블록의 한 줄이 든 `CLAUDE.md`를 옆에 둔다. Gemini CLI는 `~/.gemini/settings.json`에 셋째 블록의 항목을 더하면 `AGENTS.md`를 읽는다. 이미 있는 설정은 그대로 둔다. Windows에서는 심볼릭 링크를 만들 때 관리자 권한이나 개발자 모드가 필요하고 Git이 링크를 보통의 텍스트 파일로 받을 수 있으므로 Windows 구성원이 있는 저장소에는 한 줄짜리 텍스트 파일로 커밋한다.

```bash
R=~/lab-rules/entry.md
mkdir -p ~/.claude ~/.codex ~/.gemini ~/.kiro/steering
ln -s "$R" ~/.claude/CLAUDE.md
ln -s "$R" ~/.codex/AGENTS.md
ln -s "$R" ~/.gemini/GEMINI.md
ln -s "$R" ~/.kiro/steering/AGENTS.md
```

```text
@AGENTS.md
```

```json
{
  "context": {
    "fileName": ["AGENTS.md", "GEMINI.md"]
  }
}
```

## 도구마다 다른 한도와 권한

진입 파일의 크기에는 도구마다 한도나 권하는 길이가 있다. Codex는 이어 읽은 지침이 기본값 32KiB에 이르면 뒤의 파일을 더하지 않는다. Claude Code의 문서는 파일 하나를 200줄보다 짧게 쓰라고 권한다. Kiro의 IDE와 VS Code용 Kiro는 늘 읽는 파일 하나가 4만 자를 넘으면 경고한다. 이 책의 진입 파일은 열 줄 안팎이어서 어느 한도에도 걸리지 않는다. 한도에 걸렸다면 숫자를 늘리기 전에 진입 파일에 규칙의 본문이 들어와 있는지 본다. 진입 파일의 문장은 에이전트가 참고하는 맥락이므로 메일 발송이나 파일 삭제를 강제로 차단해야 하면 도구의 권한 설정을 함께 쓴다. 권한 설정의 이름과 형식은 도구마다 달라서 각 도구의 공식 문서를 참고한다. 도구가 바뀌어도 계속 쓸 문장은 규칙 저장소에 두고 권한 설정에는 그 규칙의 파일 위치만 적어 둔다.

## 모델 등급 표

규칙과 루프에는 모델의 등급만 적고 실제 모델 이름은 이 표에만 모아 두어 새 모델이 나올 때 이 표만 고친다. 상위 등급은 설계안 비교나 원인을 모르는 오류 추적, 다른 세션의 결과 검토처럼 판단이 필요한 작업에 배정한다. 승인된 설계안과 맞는 규칙이 있는 일은 일반 등급으로 시작한다. 정해진 형식으로 옮기거나 짧게 분류하는 작업에는 소형 등급을 쓴다. 같은 일을 두 번 실패하면 한 등급 올린다. 일이 끝난 뒤에는 규칙이나 지시서에 빠졌던 문장을 적는다. 세기와 견주기처럼 답이 하나인 일은 스크립트로 처리한다. 사용량 한도나 로그인 오류로 멈추면 에이전트는 작업을 중단하며 미리 정해 둔 대체 모델이 있을 때만 전환한다.

| 등급 | 맡기는 일 | 우리가 쓰는 모델과 확인한 날짜 |
|---|---|---|
| 상위 | 설계안을 정하는 데 필요한 비교, 원인을 모르는 오류, 다른 세션의 결과 검토 | `<모델 이름, 날짜>` |
| 일반 | 승인된 설계안과 맞는 규칙이 있는 일 | `<모델 이름, 날짜>` |
| 소형 | 정해진 형식으로 옮기기, 분류하기, 짧은 요약 | `<모델 이름, 날짜>` |
