# stweb-config

Claude Code config for the Saint Toba ("stweb") content engine. Source this
repo when starting a Claude Code on the web session so the skills below are
available automatically (no setup hook needed — they're plain files that
come along with the clone).

## Skills

- `.claude/skills/humanizer/` — mechanical + judgment pass that strips AI
  tells (dash overuse, curly quotes, emoji, slop phrases, heading case)
  from a drafted article before it goes through the content-engine audit.
