# Company jobs API: open jobs from Greenhouse, Lever, Workday and more

Examples for getting **live open jobs from any company's career board** in one consistent JSON format, using the [Company Jobs Scraper on Apify](https://apify.com/ghaziao/company-jobs-scraper?utm_source=github&utm_medium=readme&utm_campaign=launch).

Give it company names, careers page URLs or job board links. It works out which job board the company uses and returns title, seniority, location, remote, salary (when published or written in the description), department, posted date, apply link and description.

**Supported boards:** Greenhouse, Lever, Ashby, Workable, Recruitee, Personio, Teamtailor, Pinpoint, Gem, Workday (Workday needs the careers site link).

> I built this tool. This repo holds usage examples; the tool itself runs on Apify.

## Why not call each job board yourself?

You can. Most of these boards publish public job feeds. The work is in the differences: ten different formats, Workday's paging, salaries hidden in description text, remote flags that mean different things, and keeping all of it working when a board changes. The tool returns one schema for all of them, and monitor mode returns only jobs that are new since your last run.

## Quick start

1. Make a free Apify account and copy your API token from Console > Settings > API & Integrations.
2. Put it in an environment variable, never in code:
   - Windows PowerShell: `$env:APIFY_TOKEN = "your-token"`
   - macOS or Linux: `export APIFY_TOKEN=your-token`
3. Run one of the examples:

| Example | What it does |
|---|---|
| [`examples/python_quickstart.py`](examples/python_quickstart.py) | Jobs from three companies, printed as a table |
| [`examples/new_jobs_to_csv.py`](examples/new_jobs_to_csv.py) | Daily feed: only new security jobs, appended to a CSV |
| [`examples/node_quickstart.mjs`](examples/node_quickstart.mjs) | Same as the first, in Node.js |
| [`examples/http_one_call.md`](examples/http_one_call.md) | One HTTP call with curl, no library |
| [`examples/ai_agents_mcp.md`](examples/ai_agents_mcp.md) | Give Claude, Cursor or any MCP client the tool in one line |

## Ready-made examples (open and run on Apify)

**Jobs**

- [Export all jobs from a Greenhouse job board](https://apify.com/ghaziao/company-jobs-scraper/examples/greenhouse-job-board-scraper?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Export all jobs from a Lever careers page](https://apify.com/ghaziao/company-jobs-scraper/examples/lever-jobs-scraper?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Export all jobs from an Ashby job board](https://apify.com/ghaziao/company-jobs-scraper/examples/ashby-jobs-scraper?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Export jobs from a Workday career site](https://apify.com/ghaziao/company-jobs-scraper/examples/workday-jobs-scraper?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Remote engineering jobs at chosen companies](https://apify.com/ghaziao/company-jobs-scraper/examples/remote-engineering-jobs?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Job ads that show a salary range](https://apify.com/ghaziao/company-jobs-scraper/examples/jobs-with-salary-ranges?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Only new jobs, every day](https://apify.com/ghaziao/company-jobs-scraper/examples/daily-new-jobs-monitor?utm_source=github&utm_medium=example&utm_campaign=launch)

**Company Hiring Tracker**

- [Which companies on your list are hiring](https://apify.com/ghaziao/hiring-signals/examples/check-which-companies-are-hiring?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Companies building their sales team](https://apify.com/ghaziao/hiring-signals/examples/sales-hiring-signals-for-leads?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Who is hiring for a technology](https://apify.com/ghaziao/hiring-signals/examples/tech-stack-hiring-signals?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Weekly report of hiring changes](https://apify.com/ghaziao/hiring-signals/examples/weekly-hiring-change-monitor?utm_source=github&utm_medium=example&utm_campaign=launch)

**Shopify and WooCommerce**

- [Export a Shopify product catalog](https://apify.com/ghaziao/store-products-monitor/examples/shopify-products-export?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Track Shopify price drops and restocks](https://apify.com/ghaziao/store-products-monitor/examples/shopify-price-change-monitor?utm_source=github&utm_medium=example&utm_campaign=launch)
- [Export a WooCommerce store's products](https://apify.com/ghaziao/store-products-monitor/examples/woocommerce-products-export?utm_source=github&utm_medium=example&utm_campaign=launch)
- [See what a competitor has on sale](https://apify.com/ghaziao/store-products-monitor/examples/competitor-sale-tracker?utm_source=github&utm_medium=example&utm_campaign=launch)

## Example input

```json
{
  "companies": ["https://boards.greenhouse.io/gitlab", "https://jobs.lever.co/palantir", "ramp"],
  "titleKeywords": ["security", "soc"],
  "remoteOnly": true,
  "maxJobsPerCompany": 50
}
```

## Example output (a real job from 22 December 2026, shortened)

```json
{
  "jobId": "greenhouse:gitlab:8980011002",
  "companyName": "GitLab",
  "title": "Staff Backend Engineer (Python), AI Platform: Evaluations",
  "seniority": "staff",
  "isRemote": true,
  "location": "Remote, Canada; Remote, United States",
  "salaryMin": 152800,
  "salaryMax": 259200,
  "salaryCurrency": "USD",
  "salarySource": "board",
  "postedAt": "2026-12-18T14:14:33Z",
  "applyUrl": "https://job-boards.greenhouse.io/gitlab/jobs/8980011002",
  "descriptionText": "..."
}
```

Full field list: see the tool's README on Apify.

## Pricing

Pay per job saved plus a tiny fee per company read (about $0.001); filters run first, so filtered-out jobs cost nothing. Current price is on the [Apify page](https://apify.com/ghaziao/company-jobs-scraper?utm_source=github&utm_medium=readme&utm_campaign=launch). Set a maximum cost per run and it stops cleanly there.

## Use it responsibly

It reads only public job listings that companies publish for job seekers, respects robots.txt and replaces emails and phone numbers in descriptions with a placeholder. Follow each site's terms and your local law.

## Issues and requests

Open an issue on the Apify page (Issues tab) or here. Board you need that isn't supported? Say which company and I'll look.

## License

Examples in this repo: MIT.

## Related: Company Hiring Tracker

Want one row per company (open jobs, new in 7/30/90 days, trend, what changed) instead of full job lists? See [Company Hiring Tracker on Apify](https://apify.com/ghaziao/hiring-signals?utm_source=github&utm_medium=readme&utm_campaign=launch), $0.01 per company checked.
