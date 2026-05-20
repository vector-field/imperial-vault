#!/usr/bin/env python3
"""
06_Model_Censorate/dispatcher/ollama_dispatch.py
Watches Ollama_Queue/ for .task files, sends to Ollama,
writes results back to results/.
Cron: */5 * * * * python3 /path/to/ollama_dispatch.py
"""
import os, glob, requests, datetime

VAULT     = os.path.expanduser("~/imperial-vault")
QUEUE     = f"{VAULT}/06_Model_Censorate/Ollama_Queue"
RESULTS   = f"{VAULT}/06_Model_Censorate/results"
OLLAMA_URL= "http://localhost:11434/api/generate"
MODEL     = "llama3.2"  # change to your pulled model

def process_task(task_file):
    with open(task_file) as f:
        content = f.read()

    stem = os.path.basename(task_file).replace(".task", "")
    result_file = f"{RESULTS}/result-{stem}-{datetime.date.today()}.md"

    # Call Ollama (local, free)
    resp = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": content,
        "stream": False
    }, timeout=120)
    result = resp.json().get("response", "ERROR: no response")

    # Write result with YAML frontmatter
    with open(result_file, "w") as f:
        f.write(f"""---
type: result
from: DISPATCHER
to: JUSTICE
date: {datetime.date.today()}
status: submitted
summary: >-
  Ollama result for task {stem}
---

{result}
""")

    # Mark task as processed
    os.rename(task_file, task_file + ".done")
    print(f"[Dispatcher] Completed {stem}")

for task in glob.glob(f"{QUEUE}/*.task"):
    try:
        process_task(task)
    except Exception as e:
        print(f"[Dispatcher] ERROR on {task}: {e}")
