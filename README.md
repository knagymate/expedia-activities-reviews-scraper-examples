# Expedia Reviews Scraper: Python & JavaScript examples

Download reviews of Expedia activities (Things To Do) as JSON, CSV or Excel, with the score, the reviewer's country and the month of the visit.

These examples use the [Expedia Activities Reviews Scraper](https://apify.com/knagymate/expedia-activities-reviews-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Expedia.

## What you get

- Score and maximum score, so you can rescale it
- Review text, when there is one
- Date of the review and date of the activity
- Location of the reviewer, for example United States
- Several activity pages in one run
- Sorted by newest, highest or lowest score

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 33 real rows. Names, IDs, profile links and reply texts of people are removed, dates are cut to the day and long texts are shortened.

## Who it is for

- **Attractions and tour operators:** follow new visitor reviews of your own tickets and tours
- **Product managers at ticket sellers:** see what visitors complain about before you change a ticket, an entry slot or a meeting point
- **Competitor monitoring:** compare what visitors praise and criticise at similar attractions
- **Academic NLP and sentiment research:** collect review texts with ratings and dates as labels

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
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
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  startUrls: [
    {
      url: "https://www.expedia.com/things-to-do/skip-the-line-louvre-ticket-to-mona-lisa-optional-upgrades.a171593.activity-details"
    }
  ],
  maxReviewsPerActivity: 50
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/expedia-activities-reviews-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.reviewDate, item.score, item.reviewText);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

## What it costs

You pay per result plus a small start fee. ~1,000 reviews ≈ $6.00 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 reviews | $0.30 | $0.10 |
| 1,000 reviews | $6.00 | $2.00 |
| 10,000 reviews | $60.00 | $20.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/expedia-activities-reviews-scraper) always shows the current ones. The examples stop at 50 reviews, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. The dates are examples, so set your own.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Monitor new reviews | Reviews since the first day of a month. Move `cutoffDate` forward on every scheduled run. | [monitor-new-reviews.json](examples/monitor-new-reviews.json) | [Run it](https://apify.com/knagymate/expedia-activities-reviews-scraper) |
| Find complaints | Lowest scores first, to see what goes wrong most often. | [find-complaints.json](examples/find-complaints.json) | [Run it](https://apify.com/knagymate/expedia-activities-reviews-scraper) |
| Compare two attractions | Two observation decks in New York in one run. Group the results by `activityId`. | [compare-attractions.json](examples/compare-attractions.json) | [Run it](https://apify.com/knagymate/expedia-activities-reviews-scraper) |
| Find what visitors praise | Highest scores first, for the strong points of a guided tour. | [best-reviews.json](examples/best-reviews.json) | [Run it](https://apify.com/knagymate/expedia-activities-reviews-scraper) |

## FAQ

**What are the limits?** Add as many activity URLs as you need. `maxReviewsPerActivity` applies to each URL and is 100 by default.

**How exact is the date filter?** `cutoffDate` works by month. If you give a full date, the day is ignored.

**Does it work for hotels?** No. It reads Expedia activity pages only, with URLs that contain `things-to-do`.

**Why do some reviews have no text?** About half of the visitors leave only a score. These rows have a `score` and an empty `reviewText`.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Expedia and with the privacy laws that apply to you, especially if you store fields marked as personal in FIELDS.md.

## Related Actors by the same author

- [Headout Reviews Scraper](https://apify.com/knagymate/headout-reviews-scraper): customer reviews of tours, attractions and museum tickets on Headout.
- [Musement Reviews Scraper](https://apify.com/knagymate/musement-reviews-scraper): activity and attraction reviews from Musement and TUI Musement, with reviewer country and traveler type.
- [Klook Reviews Scraper](https://apify.com/knagymate/klook-reviews-scraper): activity and hotel reviews from Klook, with original and translated text and photos.
- [TourRadar Reviews Scraper](https://apify.com/knagymate/tourradar-reviews-scraper): tour reviews from TourRadar, with travel dates, photos and operator responses.
- [Hotwire Reviews Scraper](https://apify.com/knagymate/hotwire-reviews-scraper): hotel reviews from Hotwire, including Hot Rate deal pages, with management responses.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
