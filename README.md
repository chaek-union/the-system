# The System: 연구실이 에이전트와 함께 쓰는 규칙, 루프, 연구 설계도

저자: [안준용 (Joon-Yong An), 고려대학교](https://joonanlab.github.io/team/joonan)

*마지막 수정: 2026년 12월 26일*

![The System 표지](assets/the-system-cover.png)

---

## 책 소개

전화로 식당을 예약하고 오피스 문서를 정리해 주는 개인화 AI 에이전트가 빠르게 늘고 있다. 피클, 네이버 버드, 클로드 듀엣, 챗GPT 닷츠가 일상과 사무를 대신 챙긴다. 꽤 편리하다. 하지만 대학 연구실의 책상 위는 사정이 전혀 다르다. 컴퓨터 폴더 안에는 환자 임상 기록, 생명윤리 심의 서류, 투고 전 논문, 학생 평가와 심사 의견이 한데 뒤섞여 있다. 어떤 자료를 외부로 내보내지 않을지, 어떤 숫자를 근거로 채택할지 매 순간 사람이 책임을 져야 한다.

나 역시 처음에는 앞서 펴낸 [LLM-Wiki 책](https://chaek.org/books/llm-wiki-for-scientists)처럼 논문 위키와 MCP 연결만 갖추면 충분하리라 여겼다. 두세 달 굴려 보니 예상과 어긋났다. 하루에도 Claude Code, Codex, Gemini CLI, Antigravity, Kiro를 오가며 일하다 보니 어제 정해 둔 약속이 오늘 다른 도구에서 곧잘 무너졌다. 그래서 홈 디렉토리에 단일 규칙 저장소 한 곳을 두고 어떤 도구를 열든 맨 처음 그 폴더의 Markdown 파일부터 읽게 연결했다. 특정 앱에 묶인 훅이나 자동 메모리는 모두 접었다.

이 책은 내 연구실에서 석 달 넘게 매일 업무와 판단을 돌아보며 3천 건 넘는 커밋으로 규칙, 루프, 연구 설계도, 온톨로지를 고쳐 온 기록에서 출발했다. 동료 교수와 연구책임자, 박사후연구원과 대학원생이 자기 컴퓨터에서 바로 시험해 볼 수 있도록 절차와 표, 에이전트 실행 프롬프트를 함께 실었다.

본문에 등장하는 마우스 동물실험과 해마 microglia 전사체 사례는 설명을 위해 지어낸 가상의 신경면역학 연구실 이야기다. 등장인물과 코호트, 자료와 수치는 실제 연구 결과가 아니다.

---

## 목차

* [서문](chapters/preface.md)

### 1부. 파일로 적은 약속

* [1장. 개인화 에이전트 시대와 연구실의 하네스](chapters/chapter1.md)
* [2장. Git과 에이전트](chapters/chapter2.md)
* [3장. 첫날에 만들어보는 최소 하네스](chapters/chapter3.md)
* [4장. 낱말 열 개의 온톨로지](chapters/chapter4.md)
* [5장. 에이전트가 멈출 곳](chapters/chapter5.md)
* [6장. 원자료 확인과 작업 기록](chapters/chapter6.md)

### 2부. 되풀이되는 일의 루프

* [7장. 루프를 찾고 고르는 법](chapters/chapter7.md)
* [8장. 단계, 승인, 완료 근거](chapters/chapter8.md)
* [9장. 위임과 독립 검토](chapters/chapter9.md)
* [10장. 규칙과 루프를 고치는 법](chapters/chapter10.md)

### 3부. 연구 설계도

* [11장. 사람이 고르는 질문](chapters/chapter11.md)
* [12장. 실행 전에 쓰는 설계안](chapters/chapter12.md)
* [13장. 실험의 설계안](chapters/chapter13.md)
* [14장. 작은 위키가 된 논문 한 편](chapters/chapter14.md)
* [15장. 문장과 커밋의 역추적](chapters/chapter15.md)

### 4부. 같은 구조로 확장하는 연구와 교수의 일

* [16장. 약속과 근거를 잇는 연구과제 위키](chapters/chapter16.md)
* [17장. 설계안에서 나오는 슬라이드와 보고서](chapters/chapter17.md)
* [18장. 학습 모듈과 학생 훈련](chapters/chapter18.md)
* [19장. 연구실 기록과 공개 교과서 집필](chapters/chapter19.md)
* [20장. 메일, 캘린더, 행정을 묶는 연구책임자의 루프](chapters/chapter20.md)

### 5부. 연구실이 함께 쓰는 체계

* [21장. 규칙을 나누는 세 범위](chapters/chapter21.md)
* [22장. 석 달의 소고와 규칙 다듬기](chapters/chapter22.md)
* [23장. 도입하는 순서와 유지하는 시간](chapters/chapter23.md)
* [에필로그. 같이 쓰는 설계도 한 쪽](chapters/closing.md)

---

## 라이선스

이 책은 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.ko) 라이선스를 따른다. 출처를 밝히면 비상업적 목적으로 원문 그대로 공유할 수 있다. 상업적 이용과 변경한 2차 저작물의 배포는 허용하지 않는다. 자세한 내용은 [LICENSE](LICENSE)를 참고한다.

다른 저작물에서 가져온 그림과 자료는 원래 라이선스를 따른다.
