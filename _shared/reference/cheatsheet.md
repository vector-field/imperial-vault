---
type: reference
id: REF-cheatsheet
from: WORKS
to: ALL
date: 2025-05-20
status: draft
summary: >-
  Common commands and invocation patterns for the Imperial Vault.
---

# Imperial Vault — Command Cheat Sheet

## Invoke Secretariat (morning court)
```bash
cd ~/imperial-vault
claude --system-prompt-file 01_Grand_Secretariat/CLAUDE.md \
       --add-dir 01_Grand_Secretariat \
       --add-dir 03_Censorate/impeachments \
       "Hold morning court. Read all submitted memorials, pending tasks, and any impeachments. Produce a daily briefing summary and list actions requiring my mandate."
```

## Invoke a Specific Ministry
```bash
claude --add-dir 02_Justice --system-prompt-file 02_Justice/CLAUDE.md
claude --add-dir 02_War --system-prompt-file 02_War/CLAUDE.md
```

## Invoke Provincial Governor
```bash
cd 04_Provincial/my_project && claude --system-prompt-file CLAUDE.md
```

## Check Pending Tasks
```bash
grep -r "status: submitted" 01_Grand_Secretariat/task_assignments/
```

## Check Impeachments
```bash
ls -la 03_Censorate/impeachments/
```

## Manual Backup
```bash
tar -czf 06_Army/snapshots/manual-$(date +%Y%m%d%H%M).tar.gz --exclude=06_Army --exclude=.git .
```

## Queue an Ollama Task
```bash
echo "Classify: [your text]" > 06_Model_Censorate/Ollama_Queue/task-$(date +%Y%m%d%H%M).task
```

## Run Dispatcher Manually
```bash
python3 06_Model_Censorate/dispatcher/ollama_dispatch.py
```

## View Audit Log
```bash
cat 03_Censorate/diff_log/audit_run.log
```
