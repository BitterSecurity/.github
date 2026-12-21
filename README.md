# BitterSecurity Workbench

A local dashboard for sibling project checkouts, tool versions and engineering reports. Python 3.11+; no third-party Python libraries are required at runtime. Use a trusted toolchain and working directory. Tool checks run version commands from `PATH`, never the displayed project checks. This is not a sandbox, vulnerability scanner or release approval.

## Start locally

From this repository, use `python3 -m workbench` in place of `bitter`, or install the reviewed checkout with `python3 -m pip install .` in a virtual environment. `pipx install .` also provides the command. The package replaces the former `.github/doctor.py`, `.github/workspace.py` and `.github/readiness.py` scripts; `python3 -m workbench.readiness` is the standalone main-branch gate.

```sh
bitter doctor all
bitter projects ..
bitter workspace .. --live-ci --record --json > bitter-workspace.json
bitter status ..
bitter history ..
bitter replay 1 .. --json
bitter terminal ..
bitter desktop ..
```

The workspace argument defaults to the current directory. Missing checkouts or tools, failed extension checks and non-passing requested CI checks produce `attention` and exit 1 for report commands. `--live-ci` uses authenticated `gh` for read-only queries; it is off by default. On Windows the POSIX-only tooling checks can report missing tools. Desktop requires Tk for your Python build and a graphical display. The terminal view falls back to text on pipes. For Tern, review and install `tern/` with `tern plugin install ./tern`, then run `cat bitter-workspace.json`. Use sanitized files under 64 KiB. Raw output remains available in Tern.

`--record` saves each requested live observation, including extension results, in a local SQLite journal. `history` shows the latest 200 IDs for this workspace. `replay` reads the saved observation without running tools, contacting GitHub or re-evaluating extensions. It does not change files or restore sessions. The checksum detects corruption, not tampering by a user who controls the database. State is unencrypted; choose a trusted private directory with `bitter --state DIR …` (default `~/.bitter-workbench`). No automatic pruning. A workspace is keyed by a hash of its resolved path; moving it changes the history view.

For explicit standalone file snapshots, install [portage](https://github.com/BitterSecurity/portage) separately and follow its privacy and OS requirements. `bitter backup --store STORE FILE` and `bitter restore --store STORE ID NEW_FILE` call its `history` commands; they never search for files. Do not back up credentials or live databases.

## Reports and extensions

`bitter reports FILE` summarizes a [Cybertron](https://github.com/BitterSecurity/Cybertron) quality JSON report. Missing evidence is not a pass. `bitter benchmark > baseline.json` measures serialization, integrity checking and decoding of a fixed synthetic observation. Compare on the same machine using `bitter benchmark --baseline baseline.json --tolerance 0.25`. A median slowdown exceeding 25% exits 1. Do not compare across different loads or hardware.

```sh
bitter extensions example > my-checks.json
bitter extensions certify my-checks.json
bitter extensions install my-checks.json
bitter extensions list
bitter extensions remove workspace-basics
```

Extensions are data, not scripts. They may check the reported project count (including missing projects), checkout state and tool status. Certification checks compatibility with synthetic positive and negative cases, not author identity. Installing a manifest replaces the same name locally. See [versioned contracts](schemas/) and the Python builder:

```python
from workbench.extensions import ExtensionBuilder
manifest = (ExtensionBuilder('docs-ready', 'Require the docs checkout')
            .project_state('docs', 'checkout', 'checkout').build())
```

## Verified wheel installation and rollback

Use an independently reviewed full `main` SHA and the matching wheel from this repository's Workbench distribution workflow. Require a current GitHub CLI with attestation support. **Verify before executing any downloaded code**:

```sh
gh attestation verify "$WHEEL" --repo BitterSecurity/.github \
  --signer-workflow BitterSecurity/.github/.github/workflows/distribution.yml \
  --source-ref refs/heads/main --source-digest "$SHA" --signer-digest "$SHA" \
  --deny-self-hosted-runners
python3 -m venv bootstrap
bootstrap/bin/python -I -m pip install --no-index --no-deps "$WHEEL"
bootstrap/bin/bitter distribution install --root "$PRIVATE_DIR" "$WHEEL" --revision "$SHA"
```

On Windows use `bootstrap\Scripts\python.exe` and `bootstrap\Scripts\bitter.exe`. Run from a trusted location outside a checkout. Use an empty owner-only root. `distribution update` takes the same arguments with the new wheel and SHA. `distribution rollback --root DIR` rechecks the prior wheel and installed inventory before switching; `distribution status --root DIR` prints the selected executable. Use that path to run the active version. The bootstrap environment and shell PATH do not change. Keep network access for GitHub verification; perform one management operation at a time. Old installations remain on disk. The state and inventory must be trusted locally. Provenance identifies the workflow and revision, not OS code signing or notarization.

Main builds are attested and qualified on Linux, Windows and macOS. Manual publication requires the exact main revision, successful Workbench and profile checks and a new version. It does not publish to PyPI.
