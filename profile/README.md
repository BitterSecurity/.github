<p>
  <a href="https://bittersecurity.com/">
    <picture>
      <source media="(max-width: 760px)" srcset="./assets/bitter-security-compact.webp">
      <img src="./assets/bitter-security.webp" width="100%" alt="Bitter Security — Security cannot be prewritten.">
    </picture>
  </a>
</p>

**Bitter Security** builds AI systems for authorized cybersecurity research. We bring red teams and defenders together to study how security holds up when conditions change.

[Website](https://bittersecurity.com/) · [Decepticon](https://decepticon.red/) · [Docs](https://docs.decepticon.red/) · [Discord](https://discord.gg/TZUYsZgrRG) · [LinkedIn](https://www.linkedin.com/company/bittersecurity/) · [Contact](mailto:contact@bittersecurity.com) · [한국어](./README.ko.md)

## Decepticon

<p>
  <a href="https://github.com/BitterSecurity/Decepticon"><picture><source media="(max-width: 760px)" srcset="./assets/decepticon-compact.webp"><img src="./assets/decepticon.webp" width="100%" alt="Decepticon — Red team agents. Released. 102 of 104 XBOW challenges solved, black-box with vulnerability tags given as hints."></picture></a>
</p>

<p>
  <a href="https://github.com/BitterSecurity/Decepticon"><img src="https://img.shields.io/github/stars/BitterSecurity/Decepticon?style=flat-square&amp;label=stars&amp;labelColor=111113&amp;color=b82c3d" alt="GitHub stars"></a>
  <a href="https://github.com/BitterSecurity/Decepticon/releases/latest"><img src="https://img.shields.io/github/v/release/BitterSecurity/Decepticon?style=flat-square&amp;label=release&amp;labelColor=111113&amp;color=b82c3d" alt="Latest release"></a>
</p>

Decepticon coordinates specialist agents, tools and evidence inside the scope you approve. It solved **102 of 104** [XBOW validation benchmarks](https://github.com/BitterSecurity/Decepticon/blob/main/benchmark/results/README.md), and each result links to its evidence.

```sh
curl -fsSL https://decepticon.red/install -o /tmp/decepticon-install.sh
less /tmp/decepticon-install.sh   # read it before you run it
bash /tmp/decepticon-install.sh
decepticon onboard
decepticon
```

Needs Docker with Compose v2. The commands are for macOS, Linux and WSL2; [Windows has its own steps](https://github.com/BitterSecurity/Decepticon#install). Test only systems you are authorized to test.

## More projects

<p align="center">
  <a href="https://github.com/BitterSecurity/AutoBot"><picture><source media="(max-width: 760px)" srcset="./assets/autobot-compact.webp"><img src="./assets/autobot.webp" width="49%" alt="AutoBot — Blue team defense. Prototype."></picture></a>
  <a href="https://github.com/BitterSecurity/QuantumAgent"><picture><source media="(max-width: 760px)" srcset="./assets/quantum-agent-compact.webp"><img src="./assets/quantum-agent.webp" width="49%" alt="Quantum Agent — Agent runtime. Rust library."></picture></a>
  <br>
  <a href="https://github.com/BitterSecurity/portage"><picture><source media="(max-width: 760px)" srcset="./assets/portage-compact.webp"><img src="./assets/portage.webp" width="49%" alt="portage — Agent session transfer. Released."></picture></a>
  <a href="https://github.com/BitterSecurity/Vigilo"><picture><source media="(max-width: 760px)" srcset="./assets/vigilo-compact.webp"><img src="./assets/vigilo.webp" width="49%" alt="Vigilo — Smart contract research. Source only, not a current product."></picture></a>
</p>

<details>
<summary><b>Project availability</b></summary>
<br>

| Project | What is available |
| --- | --- |
| [Decepticon](https://github.com/BitterSecurity/Decepticon/releases/latest) | Released terminal client and Docker Compose stack. The Rust preview and desktop shell are not part of the installer. |
| [AutoBot](https://github.com/BitterSecurity/AutoBot) | Defensive prototypes, not a supported installed product. |
| [Quantum Agent](https://github.com/BitterSecurity/QuantumAgent) | Rust library and SDK. The harness is maintained in the same repository. |
| [portage](https://github.com/BitterSecurity/portage#status) | Local session converter. Read, write, and verification status vary by format. |
| [Vigilo](https://github.com/BitterSecurity/Vigilo/blob/main/LICENSE) | Source under BSL 1.1. Last push October 2026. Not a current product. |
| [GaaS](https://github.com/BitterSecurity/GaaS) | Not a Bitter Security product. Experimental community-energy project; not part of the company site. |
| [Cybertron](https://github.com/BitterSecurity/Cybertron) and [BugClaw](https://github.com/BitterSecurity/BugClaw) | Planned products, with no announced release dates. |

</details>

## How we learn

<p>
  <picture><source media="(max-width: 760px)" srcset="./assets/research-compact.webp"><img src="./assets/research.webp" width="100%" alt="Research informs defense, and changes in defense guide the next study."></picture>
</p>

When defenders make a change, we compare the results with the original findings. **What improved? Does the same defense work in a different environment?** Those questions guide our next study.

## Leadership

<p align="center">
  <a href="https://github.com/PurpleCHOIms"><picture><source media="(max-width: 760px)" srcset="./assets/minseok-compact.webp"><img src="./assets/minseok.webp" width="49%" alt="Minseok Choi, Co-founder, the Creator — @PurpleCHOIms on GitHub"></picture></a>
  <a href="https://github.com/NetVar1337"><picture><source media="(max-width: 760px)" srcset="./assets/markus-compact.webp"><img src="./assets/markus.webp" width="49%" alt="Markus Halvorsen, Co-founder, Security Researcher — @NetVar1337 on GitHub"></picture></a>
  <br>
  <a href="https://github.com/PurpleKIMLauren"><picture><source media="(max-width: 760px)" srcset="./assets/lauren-compact.webp"><img src="./assets/lauren.webp" width="49%" alt="Lauren Kim, Co-founder, the Strategist — @PurpleKIMLauren on GitHub"></picture></a>
</p>

<p align="center">LinkedIn: <a href="https://www.linkedin.com/in/minseokchoi917/">Minseok Choi</a> · <a href="https://www.linkedin.com/in/markus-halvorsen/">Markus Halvorsen</a> · <a href="https://www.linkedin.com/in/laurenminkim/">Lauren Kim</a></p>

## Contributing

Pick a project, read its README, and open a pull request. The [contribution guide](https://github.com/BitterSecurity/.github/blob/main/CONTRIBUTING.md) covers what we expect.

<details>
<summary><b>Local checks and maintainer tools</b></summary>
<br>

From a checkout of [BitterSecurity/.github](https://github.com/BitterSecurity/.github), run `python3 -m workbench doctor all` (Python 3.11+) or replace `all` with a project name such as `portage`. Add `--json` for automation. The check lists tool requirements and a first local check for each project. It does not install dependencies, test build caches or verify signing support. Use a trusted toolchain and follow each project's setup instructions.

Maintainers can run **Project readiness** from Actions to check the latest push workflow for each participating repository's current `main` commit. A missing, unfinished or unsuccessful run blocks the result. This is a snapshot, not a release approval.

For sibling checkouts, `python3 -m workbench workspace ..` shows local tools, missing projects and the next check per repository. Add `--json` for automation or `--live-ci` to include GitHub results using `gh`. See [Workbench](https://github.com/BitterSecurity/.github#bittersecurity-workbench) for installation, desktop, terminal, local history and extensions.

**Optional Tern views:** review the [plugin](https://github.com/BitterSecurity/.github/tree/main/tern) before running `tern plugin install ./tern` from this checkout. In a Tern shell, use `cat portage-doctor.json` or `cat cybertron-quality.json` on saved reports to filter and sort checks. The views accept schema 1 reports up to 64 KiB. The original output, command header and clipboard can still expose paths. Use sanitized reports only.

</details>

---

**Responsible disclosure** · Report security issues privately through the project's security policy, such as [Decepticon’s](https://github.com/BitterSecurity/Decepticon/security/policy). If there’s no policy, [contact us](mailto:contact@bittersecurity.com).
