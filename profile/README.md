<p>
  <a href="https://bittersecurity.com/">
    <picture>
      <source media="(max-width: 760px)" srcset="./assets/bitter-security-compact.webp">
      <img src="./assets/bitter-security.webp" width="100%" alt="Bitter Security — Security cannot be prewritten.">
    </picture>
  </a>
</p>

**Bitter Security** builds AI systems for authorized cybersecurity research. We bring red teams and defenders together to study how security holds up when conditions change.

[Website](https://bittersecurity.com/) · [Docs](https://docs.decepticon.red/) · [LinkedIn](https://www.linkedin.com/company/bittersecurity/) · [Contact](mailto:contact@bittersecurity.com) · [한국어](./README.ko.md)

## Featured projects

<p align="center">
  <a href="https://github.com/BitterSecurity/Decepticon"><picture><source media="(max-width: 760px)" srcset="./assets/decepticon-compact.webp"><img src="./assets/decepticon.webp" width="49%" alt="Decepticon — Red team agents"></picture></a>
  <a href="https://github.com/BitterSecurity/AutoBot"><picture><source media="(max-width: 760px)" srcset="./assets/autobot-compact.webp"><img src="./assets/autobot.webp" width="49%" alt="AutoBot — Blue team defense"></picture></a>
  <br>
  <a href="https://github.com/BitterSecurity/quantum-agent"><picture><source media="(max-width: 760px)" srcset="./assets/quantum-agent-compact.webp"><img src="./assets/quantum-agent.webp" width="49%" alt="Quantum Agent — Agent runtime"></picture></a>
  <a href="https://github.com/BitterSecurity/Vigilo"><picture><source media="(max-width: 760px)" srcset="./assets/vigilo-compact.webp"><img src="./assets/vigilo.webp" width="49%" alt="Vigilo — source only, not a current product"></picture></a>
</p>

## Project availability

| Project | What is available |
| --- | --- |
| [Decepticon](https://github.com/BitterSecurity/Decepticon/releases/latest) | Released terminal client and Docker Compose stack. The Rust preview and desktop shell are not part of the installer. |
| [AutoBot](https://github.com/BitterSecurity/AutoBot) | Defensive prototypes, not a supported installed product. |
| [Quantum Agent](https://github.com/BitterSecurity/quantum-agent) | Rust library and SDK. The harness is maintained in the same repository. |
| [portage](https://github.com/BitterSecurity/portage#status) | Local session converter. Read, write, and verification status vary by format. |
| [Vigilo](https://github.com/BitterSecurity/Vigilo/blob/main/LICENSE) | Source under BSL 1.1. Last push October 2026. Not a current product. |
| [GaaS](https://github.com/BitterSecurity/GaaS) | Not a Bitter Security product. Experimental community-energy project; not part of the company site. |
| [Cybertron](https://github.com/BitterSecurity/Cybertron) and [BugClaw](https://github.com/BitterSecurity/BugClaw) | Planned products, with no announced release dates. |

## Contributing

From a checkout of [BitterSecurity/.github](https://github.com/BitterSecurity/.github), run `python3 -m workbench doctor all` (Python 3.11+) or replace `all` with a project name such as `portage`. Add `--json` for automation. The check lists tool requirements and a first local check for each project. It does not install dependencies, test build caches or verify signing support. Use a trusted toolchain and follow each project's setup instructions.

Maintainers can run **Project readiness** from Actions to check the latest push workflow for each participating repository's current `main` commit. A missing, unfinished or unsuccessful run blocks the result. This is a snapshot, not a release approval.

For sibling checkouts, `python3 -m workbench workspace ..` shows local tools, missing projects and the next check per repository. Add `--json` for automation or `--live-ci` to include GitHub results using `gh`. See [Workbench](https://github.com/BitterSecurity/.github#bittersecurity-workbench) for installation, desktop, terminal, local history and extensions.

**Optional Tern views:** review the [plugin](https://github.com/BitterSecurity/.github/tree/main/tern) before running `tern plugin install ./tern` from this checkout. In a Tern shell, use `cat portage-doctor.json` or `cat cybertron-quality.json` on saved reports to filter and sort checks. The views accept schema 1 reports up to 64 KiB. The original output, command header and clipboard can still expose paths. Use sanitized reports only.

## How we learn

<p>
  <picture><source media="(max-width: 760px)" srcset="./assets/research-compact.webp"><img src="./assets/research.webp" width="100%" alt="Research informs defense, and changes in defense guide the next study."></picture>
</p>

When defenders make a change, we compare the results with the original findings. **What improved? Does the same defense work in a different environment?** Those questions guide our next study.

## Leadership

<p align="center">
  <a href="https://github.com/PurpleCHOIms"><picture><source media="(max-width: 760px)" srcset="./assets/minseok-compact.webp"><img src="./assets/minseok.webp" width="49%" alt="Minseok Choi, Owner — @PurpleCHOIms on GitHub"></picture></a>
  <a href="https://github.com/NetVar1337"><picture><source media="(max-width: 760px)" srcset="./assets/markus-compact.webp"><img src="./assets/markus.webp" width="49%" alt="Markus Halvorsen, Co-Owner — @NetVar1337 on GitHub"></picture></a>
</p>

<p align="center">LinkedIn: <a href="https://www.linkedin.com/in/minseokchoi917/">Minseok Choi</a> · <a href="https://www.linkedin.com/in/markus-halvorsen/">Markus Halvorsen</a></p>

---

**Responsible disclosure** · Report security issues privately through the project's security policy, such as [Decepticon’s](https://github.com/BitterSecurity/Decepticon/security/policy). If there’s no policy, [contact us](mailto:contact@bittersecurity.com).

<p>
  <a href="https://bittersecurity.com/"><picture><source media="(max-width: 760px)" srcset="./assets/signature-compact.webp"><img src="./assets/signature.webp" width="100%" alt="Bitter Security — Adversarial learning systems."></picture></a>
</p>
