"""Jobs from three companies, printed as a short table.

pip install apify-client
Set APIFY_TOKEN in your environment first (see README).
"""
import os

from apify_client import ApifyClient

ACTOR = "GhaziAO/company-jobs-scraper"

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor(ACTOR).call(run_input={
    "companies": ["https://boards.greenhouse.io/gitlab", "https://jobs.lever.co/palantir", "ramp"],
    "maxJobsPerCompany": 20,
})

for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    remote = "remote" if job.get("isRemote") else ""
    print(f"{job['companyName'][:18]:18} {job['title'][:45]:45} {job.get('location') or '':25} {remote}")
