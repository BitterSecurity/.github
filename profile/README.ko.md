<p>
  <a href="https://bittersecurity.com/">
    <picture>
      <source media="(max-width: 760px)" srcset="./assets/bitter-security-compact.webp">
      <img src="./assets/bitter-security.webp" width="100%" alt="Bitter Security — 보안은 미리 정해 둔 시나리오대로 움직이지 않습니다.">
    </picture>
  </a>
</p>

**Bitter Security**는 허가받은 환경에서 사이버 보안을 연구하는 AI 시스템을 만듭니다. 레드팀과 방어팀이 함께 환경이 달라져도 방어 체계가 효과적으로 작동하는지 연구합니다.

[홈페이지](https://bittersecurity.com/) · [문서](https://docs.decepticon.red/ko/introduction/overview) · [LinkedIn](https://www.linkedin.com/company/bittersecurity/) · [문의](mailto:contact@bittersecurity.com) · [English](https://github.com/BitterSecurity)

## 주요 프로젝트

<p align="center">
  <a href="https://github.com/BitterSecurity/Decepticon"><picture><source media="(max-width: 760px)" srcset="./assets/decepticon-ko-compact.webp"><img src="./assets/decepticon-ko.webp" width="49%" alt="Decepticon — 레드팀 에이전트"></picture></a>
  <a href="https://github.com/BitterSecurity/AutoBot"><picture><source media="(max-width: 760px)" srcset="./assets/autobot-ko-compact.webp"><img src="./assets/autobot-ko.webp" width="49%" alt="AutoBot — 블루팀 방어"></picture></a>
  <br>
  <a href="https://github.com/BitterSecurity/quantum-agent"><picture><source media="(max-width: 760px)" srcset="./assets/quantum-agent-ko-compact.webp"><img src="./assets/quantum-agent-ko.webp" width="49%" alt="Quantum Agent — 에이전트 런타임"></picture></a>
  <a href="https://github.com/BitterSecurity/Vigilo"><picture><source media="(max-width: 760px)" srcset="./assets/vigilo-ko-compact.webp"><img src="./assets/vigilo-ko.webp" width="49%" alt="Vigilo — 현재 제품이 아닌 소스"></picture></a>
</p>

## 프로젝트별 공개 현황

| 프로젝트 | 현재 이용할 수 있는 범위 |
| --- | --- |
| [Decepticon](https://github.com/BitterSecurity/Decepticon/releases/latest) | 터미널 클라이언트와 Docker Compose 스택이 정식 배포되었습니다. Rust 프리뷰와 데스크톱 셸은 설치 프로그램에 포함되지 않습니다. |
| [AutoBot](https://github.com/BitterSecurity/AutoBot) | 방어용 프로토타입입니다. 아직 정식 설치 제품으로 지원하지 않습니다. |
| [Quantum Agent](https://github.com/BitterSecurity/quantum-agent) | Rust 라이브러리와 SDK입니다. 하네스도 같은 저장소에서 관리합니다. |
| [portage](https://github.com/BitterSecurity/portage#status) | 로컬 세션 변환 도구입니다. 형식에 따라 읽기·쓰기 지원 범위와 검증 수준이 다릅니다. |
| [Vigilo](https://github.com/BitterSecurity/Vigilo/blob/main/LICENSE) | BSL 1.1 소스입니다. 마지막 푸시는 2026년 10월이며, 현재 제품이 아닙니다. |
| [GaaS](https://github.com/BitterSecurity/GaaS) | Bitter Security 제품이 아닙니다. 회사 사이트에 없는 실험적 커뮤니티 에너지 프로젝트입니다. |
| [Cybertron](https://github.com/BitterSecurity/Cybertron) 및 [BugClaw](https://github.com/BitterSecurity/BugClaw) | 기획 단계이며 출시 일정은 발표되지 않았습니다. |

## 기여하기

[BitterSecurity/.github](https://github.com/BitterSecurity/.github) 저장소를 내려받은 뒤 Python 3.11 이상에서 `python3 -m workbench doctor all`을 실행하세요. `all` 대신 `portage`와 같은 프로젝트 이름을 지정하거나 자동화를 위해 `--json`을 추가할 수 있습니다. 필요한 개발 도구와 첫 검사 명령을 안내합니다. 의존성을 설치하거나 빌드 캐시와 서명 지원 여부를 확인하지는 않습니다. 신뢰할 수 있는 도구를 사용하고 각 프로젝트의 설치 안내를 따라 주세요.

관리자는 Actions에서 **Project readiness**를 실행해 참여 저장소별로 현재 `main` 커밋의 최신 푸시 워크플로 결과를 확인할 수 있습니다. 실행 기록이 없거나 아직 끝나지 않았거나 성공하지 못한 경우 검사를 통과하지 못합니다. 이 결과는 확인 시점의 상태일 뿐 출시 승인이 아닙니다.

여러 저장소를 같은 상위 디렉터리에 내려받았다면 `python3 -m workbench workspace ..`로 개발 도구, 누락된 프로젝트와 다음 검사 명령을 확인하세요. 자동화에는 `--json`을 사용하고, `gh`로 GitHub 검사 결과까지 조회하려면 `--live-ci`를 추가하세요. 설치, 데스크톱, 터미널, 로컬 기록 및 확장 기능은 [Workbench 안내](https://github.com/BitterSecurity/.github#bittersecurity-workbench)를 참고하세요.

**선택 사항 — Tern 보기:** [플러그인](https://github.com/BitterSecurity/.github/tree/main/tern)을 검토한 뒤 이 저장소에서 `tern plugin install ./tern`을 실행하세요. Tern 셸에서 저장한 보고서를 `cat portage-doctor.json` 또는 `cat cybertron-quality.json`으로 열면 검사 결과를 필터링하고 정렬할 수 있습니다. 스키마 1의 64 KiB 이하 보고서를 지원합니다. 원본 출력, 명령 표시줄과 클립보드에는 경로가 노출될 수 있으니 민감한 내용을 제거한 보고서만 사용하세요.

## 연구 방식

<p>
  <picture><source media="(max-width: 760px)" srcset="./assets/research-ko-compact.webp"><img src="./assets/research-ko.webp" width="100%" alt="연구 결과를 방어에 반영하고, 달라진 방어 체계를 바탕으로 다음 연구를 설계합니다."></picture>
</p>

방어팀은 연구 결과를 바탕으로 보완할 부분을 찾아 개선합니다. 그런 다음 처음에 수집한 근거를 다시 살펴보며 두 가지를 확인합니다. **무엇이 개선되었을까요? 다른 환경에서도 같은 효과가 있을까요?**

## 리더십

<p align="center">
  <a href="https://github.com/PurpleCHOIms"><picture><source media="(max-width: 760px)" srcset="./assets/minseok-ko-compact.webp"><img src="./assets/minseok-ko.webp" width="49%" alt="Minseok Choi 대표 — GitHub @PurpleCHOIms"></picture></a>
  <a href="https://github.com/NetVar1337"><picture><source media="(max-width: 760px)" srcset="./assets/markus-ko-compact.webp"><img src="./assets/markus-ko.webp" width="49%" alt="Markus Halvorsen 공동 대표 — GitHub @NetVar1337"></picture></a>
</p>

<p align="center">LinkedIn: <a href="https://www.linkedin.com/in/minseokchoi917/">Minseok Choi</a> · <a href="https://www.linkedin.com/in/markus-halvorsen/">Markus Halvorsen</a></p>

---

**보안 취약점 제보** · 취약점은 해당 프로젝트의 보안 정책에 따라 비공개로 제보해 주세요. 별도 정책이 없다면 [이메일로 문의해 주세요](mailto:contact@bittersecurity.com). [Decepticon 보안 정책](https://github.com/BitterSecurity/Decepticon/security/policy)

<p>
  <a href="https://bittersecurity.com/"><picture><source media="(max-width: 760px)" srcset="./assets/signature-compact.webp"><img src="./assets/signature.webp" width="100%" alt="Bitter Security — 적대적 학습 시스템"></picture></a>
</p>
