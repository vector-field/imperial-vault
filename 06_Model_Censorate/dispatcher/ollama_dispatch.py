#!/usr/bin/env python3
"""
06_Model_Censorate/dispatcher/ollama_dispatch.py
Caste-aware dispatcher — walks sub-folders of Ollama_Queue/,
routes each task to the model assigned to that caste.

Cron: */5 * * * * python3 /path/to/ollama_dispatch.py
"""
import os, glob, requests, datetime

VAULT      = os.path.expanduser("~/imperial-vault")
QUEUE_ROOT = f"{VAULT}/06_Model_Censorate/Ollama_Queue"
RESULTS    = f"{VAULT}/06_Model_Censorate/results"
OLLAMA_URL = "http://localhost:11434/api/generate"

# Caste → model mapping (matches model_roster.yaml)
CASTE_MODEL = {
    "secretariat":  "llama4:scout",
    "justice":      "phi4-mini",
    "war":          "mistral",
    "rites":        "phi4-mini",
    "works":        "qwen2.5-coder:7b",
    "revenue":      "mistral-small3.1",
    "provincial":   "gemma4:9b",
    "eunuch":       "deepseek-coder:1.3b",
}

def process_task(task_file, caste):
    with open(task_file) as f:
        content = f.read()

    stem = os.path.basename(task_file).replace(".task", "")
    model = CASTE_MODEL.get(caste, "llama4:scout")
    result_file = f"{RESULTS}/result-{caste}-{stem}-{datetime.date.today()}.md"

    try:
        resp = requests.post(OLLAMA_URL, json={
            "model": model,
            "prompt": content,
            "stream": False
        }, timeout=120)
        result = resp.json().get("response", "ERROR: no response")
    except Exception as e:
        result = f"ERROR: {e}"

    with open(result_file, "w") as f:
        f.write(f"""---
type: result
from: DISPATCHER
to: {caste}
date: {datetime.date.today()}
status: submitted
model: {model}
summary: >-
  Ollama result for task {stem} ({caste})
---

{result}
""")

    os.rename(task_file, task_file + ".done")
    print(f"[Dispatcher] {caste}/{stem} → {model} ✓")

for caste in os.listdir(QUEUE_ROOT):
    caste_dir = os.path.join(QUEUE_ROOT, caste)
    if not os.path.isdir(caste_dir):
        continue
    for task in glob.glob(os.path.join(caste_dir, "*.task")):
        try:
            process_task(task, caste)
        except Exception as e:
            print(f"[Dispatcher] ERROR on {task}: {e}")
