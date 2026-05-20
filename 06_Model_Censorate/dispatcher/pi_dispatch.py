#!/usr/bin/env python3
"""
06_Model_Censorate/dispatcher/pi_dispatch.py
Watches Pi_Queue/ for .task files, sends to Pi API,
writes results back to results/.
Cron: */10 * * * * python3 /path/to/pi_dispatch.py
"""
import os, glob, requests, datetime

VAULT   = os.path.expanduser("~/imperial-vault")
QUEUE   = f"{VAULT}/06_Model_Censorate/Pi_Queue"
RESULTS = f"{VAULT}/06_Model_Censorate/results"
PI_URL  = "https://api.pi.ai/chat"  # adjust to actual Pi API endpoint
PI_KEY  = os.environ.get("PI_API_KEY", "")

for task in glob.glob(f"{QUEUE}/*.task"):
    with open(task) as f:
        content = f.read()

    stem = os.path.basename(task).replace(".task", "")
    # POST to Pi and write result — adjust per actual Pi API docs
    result = "[Pi API result placeholder — wire to actual endpoint]"
    with open(f"{RESULTS}/pi-result-{stem}.md", "w") as f:
        f.write(f"---\ntype: result\nfrom: DISPATCHER\nstatus: submitted\n---\n\n{result}\n")
    os.rename(task, task + ".done")
