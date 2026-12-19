"""Run the Actor once and print the results.

pip install -r requirements.txt
export APIFY_TOKEN=<your token from https://console.apify.com/settings/integrations>
python quickstart.py
"""

import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "startUrls": [
        {
            "url": "https://www.expedia.com/things-to-do/skip-the-line-louvre-ticket-to-mona-lisa-optional-upgrades.a171593.activity-details"
        }
    ],
    "maxReviewsPerActivity": 50
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/expedia-activities-reviews-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("reviewDate"), item.get("score"), item.get("reviewText"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
