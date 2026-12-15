"""Daily feed: only security jobs that are new since the last run, appended to a CSV.

Run it once a day (Windows Task Scheduler, cron), or use a schedule in Apify Console.
The first run saves nothing and just remembers what exists (emitAllOnFirstRun false).

pip install apify-client
"""
import csv
import os
from pathlib import Path

from apify_client import ApifyClient

ACTOR = "GhaziAO/company-jobs-scraper"
OUT = Path("new_security_jobs.csv")
COLUMNS = ["postedAt", "companyName", "title", "location", "isRemote", "salaryText", "applyUrl"]

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor(ACTOR).call(run_input={
    "companies": ["gitlab", "https://jobs.lever.co/palantir", "ramp", "https://jobs.ashbyhq.com/notion"],
    "titleKeywords": ["security", "soc", "grc", "detection"],
    "onlyNewJobs": True,
    "monitorName": "security-feed",
    "emitAllOnFirstRun": False,
})

new_file = not OUT.exists()
count = 0
with OUT.open("a", newline="", encoding="utf-8") as fh:
    writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
    if new_file:
        writer.writeheader()
    for job in client.dataset(run["defaultDatasetId"]).iterate_items():
        writer.writerow(job)
        count += 1
print(f"{count} new jobs added to {OUT}")
