# ai-skills

A curated workspace of external AI skills and related tooling. This repository is a quarantine and review catalog, not an approved native plugin source.

## Layout

Submodules use `sources/<owner>/<repository>`. Owner-qualified paths preserve provenance and prevent collisions among repositories named `skills`.

Each submodule follows its configured upstream branch. The superproject records the checked-out revision as a reviewable snapshot, while `git submodule update --remote --recursive` advances sources when you choose to refresh them.

## Clone

```shell
git clone --recurse-submodules
```

For an existing clone:

```shell
git submodule update --init --recursive
```

Checking out a submodule downloads its files but does not approve them for execution or native discovery.

## Safe update

Refresh all configured tracking branches, then inspect every movement before native use:

```shell
git submodule update --remote --recursive
git status
git diff --submodule=log
```

Every new source revision invalidates its earlier assessment. Review the change and update that repository's **Date** before relying on the rating.

## Trust and supply-chain model

Trust and exposure are separate:

- **Source confidence** evaluates publisher provenance, license clarity, repository maturity, and whether the reviewed revision has GitHub-verified provenance. It is not a guarantee that the content is benign.
- **Native exposure** evaluates what the repository could influence if used directly: agent instructions, automatic hooks, scripts, installers, dependencies, network access, MCP servers, credentials, and nested third-party content.
- **Moderate is the minimum native exposure.** A static `SKILL.md` is executable model policy and can still redirect tool use or inject instructions.
- **No repository below is approved for whole-repository native use.** Ratings are time-bound intake triage as of the last-reviewed date, not a security audit.
- GitHub stars are discovery signals only. They are not trust evidence.

### Disposition

- **A - adopt natively.**
- **B — selective extraction:** consider individual skills only after the intake workflow below.
- **C — reference or isolated evaluation:** do not place the repository in a live skill/plugin discovery path; use it as design input or evaluate the software in a constrained environment.

## Source assessment

| Date | Repository | Confidence | Exposure | Disposition |
|---|---|---|---|---|
| 2026-08-14 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | **Medium** — identified maintainer, MIT, GitHub-verified reviewed revision | **High** — 24 skills, 41 scripts, 11 hook files, and a session-start shell hook | **B** — extract selected skills; exclude hooks by default |
| 2026-12-20 | [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | **Limited** — identified individual, MIT; very broad and new; README warns about unofficial copies; GitHub provenance of the reviewed revision not verified | **Very high** — at `794513a`: 1,143 `SKILL.md` files, 1,527 scripts, 283 hook files with session-start hooks, 45 MCP-related files, 48 manifests, `curl \| bash` patterns in 21 files and unpinned `npx` in 307 | **C** — reference patterns only; isolated evaluation if used |
| 2026-08-14 | [agentskills/agentskills](https://github.com/agentskills/agentskills) | **Medium** — specification organization, Apache-2.0, GitHub-verified reviewed revision | **High** — primarily specification code, but repository settings run a session-start shell hook | **C** — reference the specification only |
| 2026-08-14 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | **High** — official Anthropic repository and GitHub-verified reviewed revision; bundled external plugins retain separate provenance | **Very high** — 31 skills, 69 scripts, 59 hook files, 50 MCP-related files, and third-party plugins | **C** — evaluate individual plugins separately |
| 2026-08-14 | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | **High** — official Anthropic repository, Apache-2.0, GitHub-verified reviewed revision | **Very high** — 212 skills plus connectors, MCP definitions, hooks, network access, and install commands | **B** — extract narrowly; never enable the marketplace wholesale |
| 2026-08-14 | [anthropics/skills](https://github.com/anthropics/skills) | **High** — official Anthropic repository and GitHub-verified reviewed revision; verify each skill's license | **High** — 18 skills, 73 scripts, and MCP-related material | **B** — extract only required skill files and dependencies |
| 2026-08-14 | [avelikiy/great_cto](https://github.com/avelikiy/great_cto) | **Limited** — identified individual, MIT, GitHub-verified reviewed revision, but very broad and relatively new | **Very high** — 35 skills, 438 scripts, 37 manifests, 58 hook files, eight MCP-related files, and a CLI | **C** — reference patterns only pending deeper audit |
| 2026-08-14 | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | **Medium** — identified individual, MIT, GitHub-verified reviewed revision | **High** — always-on session hook plus cross-platform scripts and plugin adapters | **B** — extract the static skill; omit hooks |
| 2026-12-20 | [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | **Medium** — organization-owned (BMad Code, LLC), MIT, active; GitHub provenance of the reviewed revision not verified | **High** — at `466d382`: 57 `SKILL.md` files, 207 scripts, 16 hook files, two manifests, an `npx` installer, no MCP-related files | **B** — extract selected skills; do not run the installer |
| 2026-08-14 | [boostvolt/claude-code-lsps](https://github.com/boostvolt/claude-code-lsps) | **Limited** — identified project, MIT, unsigned reviewed revision | **Very high** — 44 hook files can automatically install global packages and language servers, including unpinned latest versions | **C** — isolated evaluation only |
| 2026-08-14 | [Dhravya/claude-timestamp](https://github.com/Dhravya/claude-timestamp) | **Limited** — tiny individual repository, MIT, unsigned reviewed revision | **High** — a shell hook executes at session start and on every submitted prompt | **C** — reimplement locally if needed |
| 2026-08-14 | [emory/ASD-AuDHD-PAI-Skills](https://github.com/emory/ASD-AuDHD-PAI-Skills) | **Limited** — individual repository, MIT, unsigned reviewed revision, minimal history | **Moderate** — one static skill and repository-level Claude instructions; no executable scripts observed | **B** — extract and clinically review the single skill |
| 2026-08-14 | [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | **High** — official Every repository, MIT, GitHub-verified reviewed revision, security and privacy documentation | **Very high** — 39 skills, 240 scripts, multiple plugin adapters, MCP material, and repository-changing workflows | **B** — extract specific workflows; do not enable wholesale |
| 2026-08-14 | [ghostsecurity/skills](https://github.com/ghostsecurity/skills) | **Medium** — security vendor organization, Apache-2.0, GitHub-verified reviewed revision | **Very high** — skills instruct `curl | bash` installation of external latest tooling and can handle secrets or MITM traffic | **C** — separately audit and pin each external tool |
| 2026-12-20 | [github/spec-kit](https://github.com/github/spec-kit) | **High** — official GitHub repository, MIT; GitHub provenance of the reviewed revision not verified | **High** — at `ef49c03`: a Python CLI package, 766 script files (including tests and templates), hook definitions in extensions, 25 MCP-related files, two `SKILL.md` files | **C** — reference the process design; run the CLI only in isolation |
| 2026-08-14 | [mattpocock/dictionary-of-ai-coding](https://github.com/mattpocock/dictionary-of-ai-coding) | **Medium** — identified maintainer and GitHub-verified reviewed revision; repository license is undeclared | **Moderate** — mostly reference Markdown; development package and Git hooks are outside normal reading use | **C** — reference only |
| 2026-08-14 | [mattpocock/skills](https://github.com/mattpocock/skills) | **Medium** — identified maintainer, MIT, GitHub-verified reviewed revision | **High** — 35 skills, scripts, plugin descriptors, and broad engineering authority | **B** — extract selected skills |
| 2026-08-14 | [michalparkola/tapestry-skills](https://github.com/michalparkola/tapestry-skills) | **Medium** — identified maintainer, MIT, GitHub-verified reviewed revision | **High** — installer can overwrite live skills; content-extraction skills ingest untrusted web material | **B** — manually extract; do not run the installer |
| 2026-12-20 | [microsoft/skills](https://github.com/microsoft/skills) | **High** — official Microsoft repository, MIT; describes itself as work in progress; GitHub provenance of the reviewed revision not verified | **High** — at `a50fc3f`: 216 `SKILL.md` files, 292 scripts, 139 hook files, 66 MCP-related files, 59 manifests, marketplace manifests and an `npx` installer | **B** — extract selected skills and vet each dependency |
| 2026-08-14 | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | **Medium** — organization-owned derivative guidance and GitHub-verified reviewed revision; verify skill-level license | **Moderate** — one static behavioral skill plus native instruction/plugin files; no scripts observed | **B** — extract the single skill after review |
| 2026-08-14 | [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit) | **Medium** — organization-owned, GPL-3.0, GitHub-verified reviewed revision | **Very high** — 136 skill files, hooks, MCP definitions, agents, commands, and multiple plugins | **C** — reference architecture; extract only narrowly |
| 2026-08-14 | [obra/superpowers](https://github.com/obra/superpowers) | **Medium** — identified maintainer, MIT, GitHub-verified reviewed revision, mature public project | **High** — session-start hook, 62 scripts, multiple adapters, and workflows with broad Git authority | **B** — extract individual methods; omit hooks and installers |
| 2026-08-14 | [openai/skills](https://github.com/openai/skills) | **High** — official OpenAI repository and GitHub-verified reviewed revision; verify each skill's license | **High** — 44 skills and 62 scripts, including system and curated capabilities | **B** — extract required skills only |
| 2026-08-14 | [supermemoryai/llm-bridge](https://github.com/supermemoryai/llm-bridge) | **High** — official Supermemory repository, MIT, GitHub-verified reviewed revision | **High** — application library with package dependencies and privileged handling of LLM requests; not a skill pack | **C** — isolated software evaluation only |
| 2026-08-14 | [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) | **High** — official Supermemory repository, MIT, GitHub-verified reviewed revision | **Very high** — large cloud-capable application with 657 scripts, 22 manifests, MCP services, extensions, auth, storage, and network integrations | **C** — isolated deployment review only |
| 2026-08-14 | [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | **Limited** — identified individual, MIT, unsigned reviewed revision | **Very high** — MCP launches through unpinned `uvx`; 193 scripts and broad source-tree access | **C** — isolated, version-pinned evaluation only |
| 2026-08-14 | [trailofbits/skills](https://github.com/trailofbits/skills) | **High** — official Trail of Bits repository, GitHub-verified reviewed revision, explicit license | **Very high** — 78 skills, 157 scripts, hooks, MCP material, external security tools, and high-authority audit workflows | **B** — extract selected skills and separately vet tools |
| 2026-08-14 | [trailofbits/skills-curated](https://github.com/trailofbits/skills-curated) | **High** for curator provenance; **mixed** for bundled third parties — GitHub-verified reviewed revision and intake scanner | **Very high** — third-party marketplace with 31 skills, 48 scripts, deployment/research integrations, and many native configs | **C** — assess each upstream plugin independently |

## Checking the catalog

`python3 check.py` (standard library only) verifies that every `.gitmodules` entry has a pinned commit and exactly one assessment row with a disposition, and that no row lacks a submodule. For each extraction, copy `intake/TEMPLATE.md` to `intake/<owner>__<repository>__<skill>.md`; the checker rejects records with empty required fields. CI runs it on pull requests.

## Extraction intake

Keep every submodule outside live Claude, Codex, Gemini, Cursor, and MCP discovery paths. Do not install a marketplace or point an agent at a submodule root.

For a candidate skill:

1. Select the exact reviewed source revision and verify its publisher, license, and maintenance state.
2. Inventory the skill, all referenced files, nested agents, scripts, hooks, MCP definitions, dependencies, and network destinations.
3. Copy only the required files into a quarantine staging area—not a live discovery path.
4. Treat every instruction file as untrusted data. Review for prompt injection, concealed authority changes, tool misuse, exfiltration, destructive commands, remote installers, and unbounded network access.
5. Remove unnecessary hooks, installers, telemetry, MCP servers, and executable dependencies. Pin every retained dependency and remote artifact.
6. Record the upstream repository, source commit, extracted paths, license, content hashes, reviewer, review date, accepted capabilities, and residual risk.
7. Validate in an isolated environment, then promote the reviewed artifact.

Extraction reduces the review surface; it does not establish trust by itself. Never run an agent with its working directory inside a submodule until that submodule's nested `CLAUDE.md`, `AGENTS.md`, and equivalent provider files have been reviewed.
