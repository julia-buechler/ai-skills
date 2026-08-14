# ai-skills

A curated, pinned workspace of external AI skills and related tooling. The collection mirrors Julia's [AI skills GitHub Star list](https://github.com/stars/julia-buechler/lists/ai-skills) as Git submodules so each upstream repository remains independently attributable and updateable.

## Layout

Submodules use `sources/<owner>/<repository>`. Owner-qualified paths preserve provenance and prevent collisions among repositories named `skills`.

## Clone

```shell
git clone --recurse-submodules https://github.com/julia-buechler/ai-skills.git
```

For an existing clone:

```shell
git submodule update --init --recursive
```

## Update

Refresh submodules on a branch, review every changed gitlink, and commit only intentional updates:

```shell
git submodule update --remote --recursive
git status
git diff --submodule=log
```

Submodule content is external and untrusted. Review upstream changes before running code, installing dependencies, or adopting instructions.

## Sources

| Repository | Purpose |
|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Production-grade engineering skills for coding agents |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Agent Skills specification and documentation |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Official Claude Code plugin directory |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Plugins for Claude knowledge-work workflows |
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's public Agent Skills |
| [avelikiy/great_cto](https://github.com/avelikiy/great_cto) | Business-function agents and engineering workflows |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | ADHD-friendly agent response guidance |
| [boostvolt/claude-code-lsps](https://github.com/boostvolt/claude-code-lsps) | Claude Code language-server plugins |
| [Dhravya/claude-timestamp](https://github.com/Dhravya/claude-timestamp) | Claude timestamp utility |
| [emory/ASD-AuDHD-PAI-Skills](https://github.com/emory/ASD-AuDHD-PAI-Skills) | Personal AI skills for autism and demand avoidance support |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | Compound Engineering workflows |
| [ghostsecurity/skills](https://github.com/ghostsecurity/skills) | Application-security skills |
| [mattpocock/dictionary-of-ai-coding](https://github.com/mattpocock/dictionary-of-ai-coding) | Plain-language AI coding glossary |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Engineering-focused agent skills |
| [michalparkola/tapestry-skills](https://github.com/michalparkola/tapestry-skills) | Skills for downloading articles, PDFs, and transcripts |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | Coding guidance derived from LLM failure observations |
| [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit) | Context-engineering skills for coding agents |
| [obra/superpowers](https://github.com/obra/superpowers) | Agentic development methodology and skills framework |
| [openai/skills](https://github.com/openai/skills) | OpenAI Codex skills catalog |
| [supermemoryai/llm-bridge](https://github.com/supermemoryai/llm-bridge) | LLM input-format interoperability |
| [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) | Local-capable memory and context engine |
| [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | Local-first code intelligence graph |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Security research and audit skills |
| [trailofbits/skills-curated](https://github.com/trailofbits/skills-curated) | Community-vetted security skill marketplace |
