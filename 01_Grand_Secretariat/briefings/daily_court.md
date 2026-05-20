---
type: briefing
id: BRIEF-daily
from: SECRETARIAT
to: EMPEROR
date: YYYY-MM-DD
priority: routine
status: draft
summary: >-
  Daily court briefing dashboard — all memorials awaiting imperial mandate.
---

# Daily Court Dashboard

```dataview
TABLE type, from, priority, status
FROM ""
WHERE status = "submitted" AND mandate_required = true
SORT priority DESC
```

## Pending Task Assignments

```dataview
TABLE from, to, priority
FROM "01_Grand_Secretariat/task_assignments"
WHERE status = "draft" OR status = "submitted"
SORT priority DESC
```

## Recent Impeachments

```dataview
TABLE from, priority
FROM "03_Censorate/impeachments"
WHERE status != "resolved"
SORT priority DESC
```
