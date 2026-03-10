---
name: apify
description: Apify web scraping platform integration. Run pre-built scrapers (Actors) for YouTube transcripts, Twitter/X, CNBC news, Bloomberg news, and more. Use when the agent needs to scrape websites, extract data, or fetch transcripts/articles/tweets.
metadata: {"openclaw":{"requires":{"env":{"APIFY_API_TOKEN":"required"}}}}
---

# Apify Web Scraping Platform

Run pre-built cloud scrapers (Actors) for YouTube, Twitter/X, financial news, and thousands more targets. No custom code needed — Actors output clean JSON/CSV.

## Authentication

All requests use token-based auth:
- Base URL: `https://api.apify.com/v2`
- Pass token as query param: `?token=$APIFY_API_TOKEN`
- Or header: `Authorization: Bearer $APIFY_API_TOKEN`

## Core API Endpoints

### Run an Actor (async)
```bash
curl -X POST "https://api.apify.com/v2/acts/{ACTOR_ID}/runs?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ INPUT_JSON }'
```
Returns a run object with `id` and `defaultDatasetId`.

### Run an Actor (sync — wait for results)
```bash
curl -X POST "https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ INPUT_JSON }'
```
Waits for completion and returns dataset items directly. Best for short runs (<5 min).

### Check Run Status
```bash
curl "https://api.apify.com/v2/actor-runs/{RUN_ID}?token=$APIFY_API_TOKEN"
```

### Get Results from Dataset
```bash
curl "https://api.apify.com/v2/datasets/{DATASET_ID}/items?token=$APIFY_API_TOKEN&format=json"
```
Supports `format=json`, `format=csv`, `format=xlsx`.

---

## Recommended Actors by Use Case

### YouTube Transcripts

**Primary: `george.the.developer/youtube-transcript-scraper`**
Uses YouTube's InnerTube API. No API key needed. Supports auto-generated captions, multi-language, bulk URLs.
```bash
curl -X POST "https://api.apify.com/v2/acts/george.the.developer~youtube-transcript-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.youtube.com/watch?v=VIDEO_ID"], "language": "en"}'
```

**Alternative: `scrape-creators/best-youtube-transcripts-scraper`**
```bash
curl -X POST "https://api.apify.com/v2/acts/scrape-creators~best-youtube-transcripts-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.youtube.com/watch?v=VIDEO_ID"]}'
```

**YouTube Channel Scraper: `runtime/youtube-channel-scraper`**
Scrape all videos from a channel (with optional transcript extraction).

---

### Twitter / X

**Primary: `apidojo/tweet-scraper`** (Tweet Scraper V2)
Fast search, URL, list, and profile scraping. ~$0.40 per 1,000 tweets.
```bash
curl -X POST "https://api.apify.com/v2/acts/apidojo~tweet-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms": ["$AAPL", "stock market"], "maxTweets": 100, "sort": "Latest"}'
```

**Alternative: `xtdata/twitter-x-scraper`**
Real-time authentic data, no rate limits.
```bash
curl -X POST "https://api.apify.com/v2/acts/xtdata~twitter-x-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms": ["finance news"], "maxItems": 50}'
```

**Profiles: `web.harvester/twitter-scraper`**
Scrape tweets and profiles from any X account.

---

### CNBC News

**Primary: `maria.f/cnbc-scraper`**
Scrape CNBC articles, filter by topic/author/date.
```bash
curl -X POST "https://api.apify.com/v2/acts/maria.f~cnbc-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"maxItems": 50}'
```

**Alternative: `timgreen/fast-news-scraper`**
Multi-source news scraper covering CNBC, NYT, AP, Reuters, NPR. Bypasses CNBC PRO paywall.
```bash
curl -X POST "https://api.apify.com/v2/acts/timgreen~fast-news-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"sources": ["cnbc"], "maxArticles": 50}'
```

---

### Bloomberg News

**Primary: `romy/bloomberg-news-scraper`**
Extracts Bloomberg articles including paywalled content.
```bash
curl -X POST "https://api.apify.com/v2/acts/romy~bloomberg-news-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"maxItems": 30}'
```

**By Category: `piotrv1001/bloomberg-category-news-scraper`**
Scrape by section: Markets, Economics, Technology, Politics.
```bash
curl -X POST "https://api.apify.com/v2/acts/piotrv1001~bloomberg-category-news-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"category": "markets"}'
```

---

### General News

**`proscraper/news-articles-scraper`** — Multi-source news aggregator
**`harvestlabs/news-aggregator-ai-agent`** — AI-powered news aggregation
**`dorcy/advanced-news-scraper`** — Advanced filtering and extraction

---

## Scheduling Actors

Schedule regular scraping runs via the API:
```bash
curl -X POST "https://api.apify.com/v2/schedules?token=$APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "daily-cnbc-scrape",
    "cronExpression": "0 8 * * *",
    "actions": [{"type": "RUN_ACTOR", "actorId": "maria.f/cnbc-scraper", "runInput": {"maxItems": 50}}]
  }'
```

## Actor Slug Format

In API calls, replace `/` with `~` in actor slugs:
- `apidojo/tweet-scraper` → `apidojo~tweet-scraper`
- `maria.f/cnbc-scraper` → `maria.f~cnbc-scraper`

## Cost Guide

- Free tier available for testing
- Typical costs: ~$0.001-0.01 per result
- YouTube transcripts: ~$0.01-0.05 per video
- Twitter: ~$0.40 per 1,000 tweets
- News articles: varies by actor

## Important Notes

- Actor slugs use `~` separator in API URLs (not `/`)
- Sync endpoints timeout after ~5 min; use async + polling for large jobs
- Results are stored in datasets accessible via the dataset API
- All actors run in Apify cloud — no VPS resources consumed
