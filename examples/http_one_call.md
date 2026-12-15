# One HTTP call, no library

Apify can run the tool and return the jobs in the same request (for runs under about 5 minutes):

```bash
curl -X POST \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["gitlab", "ramp"], "maxJobsPerCompany": 20}' \
  "https://api.apify.com/v2/acts/GhaziAO~company-jobs-scraper/run-sync-get-dataset-items"
```

The answer is a JSON array of jobs. For bigger runs, start the run and read the dataset when it finishes (see the Python examples).

Windows PowerShell:

```powershell
$body = '{"companies": ["gitlab", "ramp"], "maxJobsPerCompany": 20}'
Invoke-RestMethod -Method Post -ContentType "application/json" `
  -Headers @{ Authorization = "Bearer $env:APIFY_TOKEN" } -Body $body `
  -Uri "https://api.apify.com/v2/acts/GhaziAO~company-jobs-scraper/run-sync-get-dataset-items"
```
