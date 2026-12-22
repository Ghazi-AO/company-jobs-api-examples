"""Run Company Hiring Tracker for a few companies and print one line each.

Needs: pip install apify-client, and your Apify token in the APIFY_TOKEN environment variable.
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("ghaziao/hiring-signals").call(run_input={"companies": ["gitlab", "palantir", "ramp"]})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row)
