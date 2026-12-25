# 부록 G. 공개 자료

이 책과 같은 문제를 다룬 공개 자료다. 모두 2026-12-22에 웹에서 열어 보았다. `일부`라고 적은 자료는 전체를 읽지 않았으므로 관계 칸에는 읽은 부분만 적었다. 자료를 읽은 범위에서는 두 가지를 찾지 못했다. 하나는 시작 조건, 승인과 완료 근거를 갖춘 연구실 절차의 묶음이다. 다른 하나는 사람과 에이전트가 함께 쓰는 연구 업무의 온톨로지다. 모든 공개 자료를 찾아본 것은 아니므로 없다고 말할 수는 없다. 이 책의 2부와 3장은 그 두 자리를 채우려고 썼다. 도구 회사의 글은 주로 소프트웨어 개발을 예로 들므로 연구에 옮길 때는 질문을 정하고 근거를 판단하는 단계를 더해야 한다. 링크가 바뀌었거나 더 맞는 자료를 알면 책의 저장소에 알려 준다. 판을 고칠 때 이 표의 날짜도 함께 고친다.

## 에이전트의 지침과 하네스

| 자료 | 만든 곳 | 이 책과의 관계 |
|---|---|---|
| [AGENTS.md](https://agents.md/) | Agentic AI Foundation이 관리 | 여러 도구가 읽는 지침 파일의 공통 형식이다. [2장](../chapters/chapter2.md)의 진입 파일이 이 형식을 따른다 |
| [How Claude remembers your project](https://code.claude.com/docs/en/memory)(일부) | Anthropic | 지침은 맥락이고 강제가 아니라고 밝힌다. [부록 A](a.md)의 표에 썼다 |
| [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)(일부) | OpenAI | 전역에서 현재 폴더까지 지침을 이어 읽고 크기에 한도가 있다. [부록 A](a.md)의 표에 썼다 |
| [Provide context with GEMINI.md files](https://geminicli.com/docs/cli/gemini-md/) | Google | 읽을 파일 이름을 설정으로 바꾼다. [부록 A](a.md)의 표에 썼다 |
| [Steering](https://kiro.dev/docs/steering/) | Kiro | 항상 읽기, 파일별 읽기와 필요할 때 읽기를 나눈다. [부록 A](a.md)의 표에 썼다 |
| [Agent Skills](https://agentskills.io/) | Anthropic이 처음 만든 공개 형식 | 한 가지 작업의 방법을 폴더와 `SKILL.md`로 묶는다. [6장](../chapters/chapter6.md)의 표에서 스킬이라고 부른 것이다 |
| [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Anthropic 2025 | 필요한 정보만 골라 넣는 원리다. 색인을 거쳐 규칙을 읽는 이유와 같다 |
| [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | Anthropic 2025 | 진행 기록과 Git으로 다음 세션에 일을 넘긴다. [5장](../chapters/chapter5.md)의 작업 기록과 견준다. 예는 웹 앱 개발이다 |
| [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps) | Anthropic 2026 | 만드는 에이전트와 평가하는 에이전트를 나눈다. [8장](../chapters/chapter8.md)의 독립 검토와 견준다 |
| [Harness engineering](https://openai.com/index/harness-engineering/) | OpenAI 2026 | 짧은 `AGENTS.md`와 저장소의 문서로 소프트웨어 팀이 일한 기록이다 |
| [llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | Karpathy 2026 | [LLM-Wiki 책](https://chaek.org/books/llm-wiki-for-scientists)의 출발점이다. 이 책은 위키 위에 절차와 설계도를 더한다 |

## 연구에서 에이전트를 쓰는 방법

| 자료 | 만든 곳 | 이 책과의 관계 |
|---|---|---|
| [Ten Simple Rules for AI-Assisted Coding in Science](https://arxiv.org/html/2510.22254v2) | Bridgeford et al. 2025, arXiv | 과학 코드의 준비, 시험과 검토를 다룬다. 이 책은 코드 밖의 연구 과정까지 다룬다 |
| [Integrating AI Coding Agents Into Scientific Research](https://arxiv.org/abs/2611.23334)(초록만) | Barnes 2026, arXiv | AI가 도운 수치 연구의 출처와 재현 수준을 여섯 단계로 나눈다. [14장](../chapters/chapter14.md)과 견준다 |
| [Agents and Skills Guidance](https://gear.doe.gov/node/43) | 미국 에너지부 GEAR | 과학 자료를 처리하는 저장소에 `AGENTS.md`와 스킬을 두는 배치를 보인다 |
| [Research Engineering OS](https://li-hongmin.github.io/Research-Engineering-OS/en/)(일부) | Li 2026 | 실험 기록, 저장소 구조, Git과 AI 도구를 다룬 짧은 책이다. 읽은 자료 가운데 이 책과 가장 가깝다 |
| [CLAUDE.md Template](https://rashidlab.github.io/lab-handbook/branding/claude-template.html) | Rashid Lab, UNC | 연구실이 프로젝트마다 쓰는 지침 견본을 공개한 예다 |
| [Agent Workflows](https://osu-car-msl.github.io/lab-setup-guide/getting-started/agent-workflows) | OSU CAR Mobility Systems Lab | 연구 코드에 쓰는 지침, 스킬과 훅을 정리한 연구실 안내서다 |
| [How, when and why to use agentic AI in our neuroscience labs](https://thetransmitter.org/artificial-intelligence/how-when-and-why-to-use-agentic-ai-in-our-neuroscience-labs) | Schuck 2026, The Transmitter | 연구책임자가 연구실의 AI 정책을 만든 과정이다. [17장](../chapters/chapter17.md)의 학생이 직접 할 일과 이어진다 |
| [graehl/agents](https://github.com/graehl/agents)(첫 화면) | 개인 공개 저장소 | 지침, 실행 기록과 용어집을 나눈 실제 예다. 한 사람의 환경에 맞추었다 |

## 재현성과 공통 어휘의 표준

| 자료 | 만든 곳 | 이 책과의 관계 |
|---|---|---|
| [Guide for Reproducible Research](https://book.the-turing-way.org/reproducible-research)(목차와 개요) | The Turing Way Community | 버전 관리, 환경, 시험과 코드 검토를 설명한 안내서다. 이 책이 생략한 방법을 여기에서 찾는다 |
| [Research Compendia](https://book.the-turing-way.org/reproducible-research/compendia) | The Turing Way Community | 자료, 코드와 글을 함께 배치하고 공개하는 묶음이다. [13장](../chapters/chapter13.md)의 논문 저장소와 견준다 |
| [FAIR principles](https://www.gofair.foundation/fair-principles) | GO FAIR Foundation | 자료를 찾고 접근하고 연결하고 다시 쓰게 하는 원칙이다. 자료를 공개할 때 적용한다 |
| [Preregistration](https://www.cos.io/initiatives/prereg) | Center for Open Science | 연구 전에 계획을 등록소에 낸다. [11장](../chapters/chapter11.md)의 설계안은 연구실 안의 작업 문서이므로 등록을 대신하지 않는다 |
| [Ten Simple Rules for Reproducible Computational Research](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003285) | Sandve et al. 2013, PLOS Computational Biology | 글의 문장을 결과와 잇는 규칙이 있다. [14장](../chapters/chapter14.md)의 경로가 이 규칙을 파일로 만든 것이다 |
| [Good enough practices in scientific computing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005510)(일부) | Wilson et al. 2017, PLOS Computational Biology | 처음 시작하는 연구자의 최소 습관을 정리했다 |
| [RO-Crate](https://www.researchobject.org/ro-crate/)(첫 화면) | RO-Crate 커뮤니티 | 연구 자료를 메타데이터와 함께 묶는 형식이다. 공개할 때 고를 수 있다 |
| [Gene Ontology overview](https://geneontology.org/docs/ontology-documentation/) | Gene Ontology Resource | 생물학 지식의 표준 낱말이다. [부록 F](f.md)에서 견준다 |
| [OBO Foundry principles](https://obofoundry.org/principles/fp-000-summary.html) | OBO Foundry | 공개 온톨로지의 식별자, 판과 용어를 안정되게 유지하는 원칙이다 |
| [PROV-O](https://www.w3.org/TR/prov-o/)(일부) | W3C 2013 | 자료, 활동과 행위자로 출처를 적는 표준이다. [부록 F](f.md)에서 견준다 |
| [SKOS Primer](https://www.w3.org/TR/skos-primer/)(일부) | W3C 2009 | 용어집과 분류표를 표현하는 어휘다. 두 언어의 용어를 잇는 단어장을 표준 형식으로 옮길 때 본다 |
