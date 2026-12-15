// Jobs from three companies, printed one per line.
// npm install apify-client
// Set APIFY_TOKEN in your environment first (see README).
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('GhaziAO/company-jobs-scraper').call({
  companies: ['https://boards.greenhouse.io/gitlab', 'https://jobs.lever.co/palantir', 'ramp'],
  maxJobsPerCompany: 20,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const job of items) {
  console.log(`${job.companyName} | ${job.title} | ${job.location ?? ''}${job.isRemote ? ' | remote' : ''}`);
}
