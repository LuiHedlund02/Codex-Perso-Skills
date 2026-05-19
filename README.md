# Codex Personal Skills

Personal Codex skills exported from a local Codex setup.

This repository intentionally excludes bundled/system skills and runtime caches. A few operational skills have been sanitized for public source control: local machine paths, deploy hosts, SSH key paths, concrete production URLs, and raw secret locations are represented as placeholders.

## Skills

- `agent-capability-eval`
- `debt-cartographer`
- `deep-research`
- `dispatch-afk-task`
- `email-marketing-bible`
- `grill-me`
- `hatch-pet`
- `impeccable`
- `improve-codebase-architecture`
- `operate-anamora-lead-pipeline`
- `operate-wuwei-mail-api`
- `parallel-pr-review`
- `prompt-master`
- `sora`
- `system-coherence-audit`
- `use-leadster-duckdb`
- `vertical-slice-delivery`
- `vertical-slice-planning`

## Install Locally

Clone the repository and copy the skill directories into your Codex skills folder:

```powershell
git clone https://github.com/LuiHedlund02/Codex-Perso-Skills.git
Copy-Item .\Codex-Perso-Skills\* "$env:USERPROFILE\.codex\skills" -Recurse -Force
```

Do not commit `.env` files, API tokens, databases, generated exports, or private deployment details to this repository.
