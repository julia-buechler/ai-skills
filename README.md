# ai-skills

A curated, pinned workspace of external AI skills and related tooling. This repository is a quarantine and review catalog, not an approved native plugin source.

## Layout

Submodules use `sources/<owner>/<repository>`. Owner-qualified paths preserve provenance and prevent collisions among repositories named `skills`.

Each gitlink pins an exact upstream commit. Pinning prevents silent movement but does not prove that the pinned content is safe.

## Clone

```shell
git clone --recurse-submodules https://github.com/julia-buechler/ai-skills.git
```

For an existing clone:

```shell
git submodule update --init --recursive
```

Checking out a submodule downloads its files but does not approve them for execution or native discovery.

## Safe update

Do not bulk-update every submodule with `git submodule update --remote`. Review and advance one source at a time:

```shell
git -C sources/<owner>/<repository> fetch origin
git -C sources/<owner>/<repository> log --oneline HEAD..origin/<default-branch>
git -C sources/<owner>/<repository> diff --stat HEAD..origin/<default-branch>
git -C sources/<owner>/<repository> checkout <approved-commit>
git add sources/<owner>/<repository>
git diff --cached --submodule=log
```

Every new gitlink invalidates the earlier assessment and requires re-review.

## Trust and supply-chain model

Trust and exposure are separate:

- **Source confidence** evaluates publisher provenance, license clarity, repository maturity, and whether the pinned commit has GitHub-verified provenance. It is not a guarantee that the content is benign.
- **Native exposure** evaluates what the repository could influence if used directly: agent instructions, automatic hooks, scripts, installers, dependencies, network access, MCP servers, credentials, and nested third-party content.
- **Moderate is the minimum native exposure.** A static `SKILL.md` is executable model policy and can still redirect tool use or inject instructions.
- **No repository below is approved for whole-repository native use.** Ratings are intake triage at the pinned commits, not a security audit.
- GitHub stars are discovery signals only. They are not trust evidence.

A targeted structural and injection-indicator review was performed on 2026-08-14. Common override phrases found in three repositories were defensive examples or tests, not apparent malicious directives. This is weak negative evidence and does not eliminate semantic prompt injection, compromised dependencies, unsafe commands, or future upstream changes.

### Disposition

- **B — selective extraction:** consider individual skills only after the intake workflow below.
- **C — reference or isolated evaluation:** do not place the repository in a live skill/plugin discovery path; use it as design input or evaluate the software in a constrained environment.
- **None are A / adopt natively.**

## Source assessment

| Repository at pinned commit | Source confidence | Native-use exposure | Disposition |
|---|---|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/be42637c5af93fdc8526b68ec2f2651b930f316c) | **Medium** — identified maintainer, MIT, verified pin | **High** — 24 skills, 41 scripts, 11 hook files, and a session-start shell hook | **B** — extract selected skills; exclude hooks by default |
| [agentskills/agentskills](https://github.com/agentskills/agentskills/tree/69ef37e9424c0a7ea9dd2293b559e43ec8176379) | **Medium** — specification organization, Apache-2.0, verified pin | **High** — primarily specification code, but repository settings run a session-start shell hook | **C** — reference the specification only |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/f8f7402b0ff3b88bf311d2efedeb6aad5841d0bb) | **High** — official Anthropic repository and verified pin; bundled external plugins retain separate provenance | **Very high** — 31 skills, 69 scripts, 59 hook files, 50 MCP-related files, and third-party plugins | **C** — evaluate individual plugins separately |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/ba3b76599cf23d928d421912b9b9477151fbace0) | **High** — official Anthropic repository, Apache-2.0, verified pin | **Very high** — 212 skills plus connectors, MCP definitions, hooks, network access, and install commands | **B** — extract narrowly; never enable the marketplace wholesale |
| [anthropics/skills](https://github.com/anthropics/skills/tree/f6656c1256d5a8adfa37db9110046ef20bac644c) | **High** — official Anthropic repository and verified pin; verify each skill's license | **High** — 18 skills, 73 scripts, and MCP-related material | **B** — extract only required skill files and dependencies |
| [avelikiy/great_cto](https://github.com/avelikiy/great_cto/tree/27f7b3b2f9761ebe7be1302aaeff50d9c3819dbd) | **Limited** — identified individual, MIT, verified pin, but very broad and relatively new | **Very high** — 35 skills, 438 scripts, 37 manifests, 58 hook files, eight MCP-related files, and a CLI | **C** — reference patterns only pending deeper audit |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/2ed064090711586e0c97a2fbbf15465fe8f1808b) | **Medium** — identified individual, MIT, verified pin | **High** — always-on session hook plus cross-platform scripts and plugin adapters | **B** — extract the static skill; omit hooks |
| [boostvolt/claude-code-lsps](https://github.com/boostvolt/claude-code-lsps/tree/03956489c6eb27aed3066c79b34a788c3ed27943) | **Limited** — identified project, MIT, unsigned pin | **Very high** — 44 hook files can automatically install global packages and language servers, including unpinned latest versions | **C** — isolated evaluation only |
| [Dhravya/claude-timestamp](https://github.com/Dhravya/claude-timestamp/tree/47ce7d3e327e5c771b5f05adfcd2dbd5b3b75e2f) | **Limited** — tiny individual repository, MIT, unsigned pin | **High** — a shell hook executes at session start and on every submitted prompt | **C** — reimplement locally if needed |
| [emory/ASD-AuDHD-PAI-Skills](https://github.com/emory/ASD-AuDHD-PAI-Skills/tree/fb4f533d55f91c53007f926c9a4b5319a0d00255) | **Limited** — individual repository, MIT, unsigned pin, minimal history | **Moderate** — one static skill and repository-level Claude instructions; no executable scripts observed | **B** — extract and clinically review the single skill |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/64c2b879a268cb8cc5cd8ea3c39df3978851de9a) | **High** — official Every repository, MIT, verified pin, security and privacy documentation | **Very high** — 39 skills, 240 scripts, multiple plugin adapters, MCP material, and repository-changing workflows | **B** — extract specific workflows; do not enable wholesale |
| [ghostsecurity/skills](https://github.com/ghostsecurity/skills/tree/3c1875a3286dbbebf890872875266b3eccd9e264) | **Medium** — security vendor organization, Apache-2.0, verified pin | **Very high** — skills instruct `curl | bash` installation of external latest tooling and can handle secrets or MITM traffic | **C** — separately audit and pin each external tool |
| [mattpocock/dictionary-of-ai-coding](https://github.com/mattpocock/dictionary-of-ai-coding/tree/251fec7ec3b08059e4203863024e6123090a54e3) | **Medium** — identified maintainer and verified pin; repository license is undeclared | **Moderate** — mostly reference Markdown; development package and Git hooks are outside normal reading use | **C** — reference only |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/8b78b531ab965735c5dc74f6f7a219e1e37326df) | **Medium** — identified maintainer, MIT, verified pin | **High** — 35 skills, scripts, plugin descriptors, and broad engineering authority | **B** — extract selected skills |
| [michalparkola/tapestry-skills](https://github.com/michalparkola/tapestry-skills/tree/80e1dc56df74d1cb849ad649c7ead9756e7929bb) | **Medium** — identified maintainer, MIT, verified pin | **High** — installer can overwrite live skills; content-extraction skills ingest untrusted web material | **B** — manually extract; do not run the installer |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | **Medium** — organization-owned derivative guidance and verified pin; verify skill-level license | **Moderate** — one static behavioral skill plus native instruction/plugin files; no scripts observed | **B** — extract the single skill after review |
| [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit/tree/8539779375f4e24b80f61476cfeaef330fa2d318) | **Medium** — organization-owned, GPL-3.0, verified pin | **Very high** — 136 skill files, hooks, MCP definitions, agents, commands, and multiple plugins | **C** — reference architecture; extract only narrowly |
| [obra/superpowers](https://github.com/obra/superpowers/tree/b36e0829c6d0140e93cfef2ca599b1b07d4a7797) | **Medium** — identified maintainer, MIT, verified pin, mature public project | **High** — session-start hook, 62 scripts, multiple adapters, and workflows with broad Git authority | **B** — extract individual methods; omit hooks and installers |
| [openai/skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) | **High** — official OpenAI repository and verified pin; verify each skill's license | **High** — 44 skills and 62 scripts, including system and curated capabilities | **B** — extract required skills only |
| [supermemoryai/llm-bridge](https://github.com/supermemoryai/llm-bridge/tree/9ebb7c70336cf4db9c1ede73a2a049d7523e58c3) | **High** — official Supermemory repository, MIT, verified pin | **High** — application library with package dependencies and privileged handling of LLM requests; not a skill pack | **C** — isolated software evaluation only |
| [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory/tree/82dae50ef458139823b3bfd3ebaaaac90ffd8a7c) | **High** — official Supermemory repository, MIT, verified pin | **Very high** — large cloud-capable application with 657 scripts, 22 manifests, MCP services, extensions, auth, storage, and network integrations | **C** — isolated deployment review only |
| [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph/tree/1a010deed6c283d4aa1e7e949e78fe3a7bcdfbb3) | **Limited** — identified individual, MIT, unsigned pin | **Very high** — MCP launches through unpinned `uvx`; 193 scripts and broad source-tree access | **C** — isolated, version-pinned evaluation only |
| [trailofbits/skills](https://github.com/trailofbits/skills/tree/304c81a8cefb6e3c029ebd0d12940ccf0713eccb) | **High** — official Trail of Bits repository, verified pin, explicit license | **Very high** — 78 skills, 157 scripts, hooks, MCP material, external security tools, and high-authority audit workflows | **B** — extract selected skills and separately vet tools |
| [trailofbits/skills-curated](https://github.com/trailofbits/skills-curated/tree/6d05be4889017b06fb15069f371afd220daffb62) | **High** for curator provenance; **mixed** for bundled third parties — verified pin and intake scanner | **Very high** — third-party marketplace with 31 skills, 48 scripts, deployment/research integrations, and many native configs | **C** — assess each upstream plugin independently |

## Extraction intake

Keep every submodule outside live Claude, Codex, Gemini, Cursor, and MCP discovery paths. Do not install a marketplace or point an agent at a submodule root.

For a candidate skill:

1. Select the exact pinned commit and verify its publisher, license, and maintenance state.
2. Inventory the skill, all referenced files, nested agents, scripts, hooks, MCP definitions, dependencies, and network destinations.
3. Copy only the required files into a quarantine staging area—not a live discovery path.
4. Treat every instruction file as untrusted data. Review for prompt injection, concealed authority changes, tool misuse, exfiltration, destructive commands, remote installers, and unbounded network access.
5. Remove unnecessary hooks, installers, telemetry, MCP servers, and executable dependencies. Pin every retained dependency and remote artifact.
6. Record the upstream repository, source commit, extracted paths, license, content hashes, reviewer, review date, accepted capabilities, and residual risk.
7. Validate in an isolated environment, then promote the reviewed artifact through the normal `ai-os` branch and pull-request workflow.

Extraction reduces the review surface; it does not establish trust by itself. Never run an agent with its working directory inside a submodule until that submodule's nested `CLAUDE.md`, `AGENTS.md`, and equivalent provider files have been reviewed.
