# 가상의 신경면역학 연구실

책의 모든 장이 쓰는 예다. 연구실, 사람, 인용한 논문, 마우스 코호트와 수치는 모두 지어냈다.

이 연구실은 성체 마우스에서 말초 염증 자극이 뇌의 선천면역 세포인 microglia의 반응에 어떻게 이어지는지 연구한다. 주로 마우스 동물실험(주사, 관류 고정, 뇌 절편 면역형광염색, 공초점 영상 정량)과 microglia 전사체 분석을 함께 수행한다. 네 사람이 서로 다른 에이전트 도구를 쓴다.

| 구성원 | 하는 일 |
|---|---|
| 연구책임자 | 연구의 물음을 정하고 동물실험 윤리, 논문과 연구과제를 책임진다 |
| 박사후연구원 | 연구과제의 보고서를 쓰고 공동연구와 실험 설계 검토를 맡는다 |
| 대학원생 A | 마우스 해마에서 분리한 microglia의 서열과 정량 자료를 분석한다 |
| 대학원생 B | 마우스 동물실험, 관류 고정과 뇌 절편 면역염색 정량을 맡는다 |

2026년 11월에 학부 연구생 한 명이 들어와 17장에 나온다.

## 폴더

| 이 폴더의 위치 | 연구실에서의 위치 | 내용 |
|---|---|---|
| [lab-rules/](lab-rules/entry.md) | `~/lab-rules/` | 채운 규칙 저장소와 [루프](lab-rules/loops/index.md) |
| [research/microglia-lps/](research/microglia-lps/entry.md) | `~/research/microglia-lps/` | 논문 저장소: 분석 코드, [작업 기록](research/microglia-lps/worklog.md), [지시서와 인계](research/microglia-lps/delegation/2026-09-17-fig1.md), [설계안](research/microglia-lps/design/question.md), [연구 설계도](research/microglia-lps/blueprint/index.md) |
| [research/recovery-lps/](research/recovery-lps/design/hypothesis.md) | `~/research/recovery-lps/` | 학부 연구생이 쓴 가설 한 장 |
| [grants/neuroimmune-lps/](grants/neuroimmune-lps/evidence.md) | `~/grants/neuroimmune-lps/` | 과제의 [설정](grants/neuroimmune-lps/grant.json), [공고의 요구 사항](grants/neuroimmune-lps/call.md), 목표별 근거, [원본과 제출 기록](grants/neuroimmune-lps/sources.md), [발표 설계안](grants/neuroimmune-lps/slides/2026-11-27-review.md). 2026-11-24의 모습이다 |
| [modules/](modules/index.md) | `~/lab-modules/` | 학습 모듈 두 쪽 |
| [textbook/mouse-neuroimmune-guide/](textbook/mouse-neuroimmune-guide/DESIGN.md) | `~/textbooks/mouse-neuroimmune-guide/` | 공개 교과서 설계안과 [1장 계획서](textbook/mouse-neuroimmune-guide/ch01/PLAN.md) |
| [methods/](methods/min-reads.md) | `~/methods-workbench/01_microglia_rnaseq/02_filtering/` | 방법 하나에 모은 연구별 설정. 부록 E에 나온다 |
| [my-rules/](my-rules/entry.md) | `~/my-rules/` | 대학원생 A의 개인 진입 파일. 연구실 규칙과 다른 줄이 하나 있다 |
| [adoption/](adoption/steps.md) | 연구책임자의 저장소 | [처음 상태](adoption/current-state.md), 도입 단계, [매달 점검](adoption/monthly/2026-11.md), [학생에게 알리는 한 쪽](adoption/records-notice.md) |
| `shared/incoming/2026-11-16/` | `~/Shared/incoming/2026-11-16/` | 서열 분석실에서 받은 회복기(7일차) 자료. 시험하려고 문제 두 개를 넣었고 파일마다 서열은 24개만 넣었다. 루프를 직접 시험하려면 `intake.md`를 지우고 시작한다 |
| `shared/projects/recovery-lps/` | `~/Shared/projects/recovery-lps/` | 회복기 라이브러리의 표 |
| `shared/projects/microglia-lps/` | `~/Shared/projects/microglia-lps/` | 분석의 입력과 결과 |
| `shared/papers/microglia-lps/` | `~/Shared/papers/microglia-lps/` | 완성한 그림과 그림에 쓴 값 |

규칙과 과제의 문서에 나오는 `check_links.py`, `check_grants.py`와 `check_loop_spec.py`는 책의 `templates/checks/`에 있다. 연구실에서는 `Shared`의 파일을 Git에 올리지 않는다. 여기서는 독자가 결과를 열어 볼 수 있게 함께 넣었다. 자료 코드 표의 커밋은 이 책 저장소의 커밋이므로 `git show`로 볼 수 있다. 커밋의 날짜는 책을 쓴 날이어서 문서에 적힌 날짜와 다르다. 설계안(`203e71c`)을 먼저 커밋한 뒤 분석 코드와 결과(`4f95849`)를 커밋해 11장의 순서를 지켰다.

## 분석의 재현

Python 3만 있으면 이 폴더에서 다음 명령으로 결과와 그림을 다시 만든다.

```bash
P=shared/projects/microglia-lps
A=research/microglia-lps/analysis
python3 $A/01_score.py --input $P/input --results $P/results
python3 $A/02_challenge.py --results $P/results
python3 $A/03_cytokine.py --results $P/results
python3 $A/fig1.py --results $P/results --figures shared/papers/microglia-lps
```

입력 자료는 책 저장소의 `scripts/make_mouse_data.py`가, 회복기 자료는 `scripts/make_mouse_delivery.py`가 지어낸 것이다.
