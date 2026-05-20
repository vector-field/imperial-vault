---
type: reference
id: REF-failures
from: WORKS
to: ALL
date: 2025-05-20
status: draft
summary: >-
  Common failure modes and troubleshooting steps for the Imperial Vault.
---

# Failure Modes & Troubleshooting

## Censorate Hook Blocking Commits
The hook runs async (background `&`) so it shouldn't block. If it does:
- Check `03_Censorate/diff_log/audit_run.log`
- Last resort: `git commit --no-verify` (log it as an emergency edict)

## Ollama Dispatcher Not Picking Up Tasks
1. Confirm Ollama is running: `ollama list`
2. Check file extension — queue files must end in `.task`, not `.txt`
3. Run dispatcher manually: `python3 06_Model_Censorate/dispatcher/ollama_dispatch.py`

## Agent Writing Outside Its Scope
- This is what Censorate is for
- Trace the commit: `git log --oneline -- [file]`
- Tighten the offending agent's CLAUDE.md with explicit prohibitions
- Revert if necessary and update registry permissions

## Context Bloat in Long Sessions
- Use `07_Archives/` — summarize old memorials into compressed changelogs
- Move originals to `07_Archives/superseded/`
- Start each session with only the current briefing plus archive summary

## Dispatcher Errors
- Check that the dispatcher scripts are executable
- Verify Python dependencies: `pip install requests`
- Check Ollama: `ollama serve` (must be running)
