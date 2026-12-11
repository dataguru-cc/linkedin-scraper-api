# LinkedIn Scraper API

Scrape LinkedIn with a JSON API. This repo has working Python examples for DataGuru's LinkedIn scraper APIs: LinkedIn Company, LinkedIn Job, LinkedIn Post and LinkedIn Profile.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0022 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## LinkedIn APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [LinkedIn Company](#linkedin-company) | Scrape a LinkedIn company page for name, website, industry, headquarters, size, employee count and affiliated pages. | $0.0022 | [https://dataguru.cc/apis/linkedin-company/](https://dataguru.cc/apis/linkedin-company/) |
| [LinkedIn Job](#linkedin-job) | Scrape a LinkedIn job posting for title, company, location, workplace type, seniority, employment type, applicants, compensation and description. | $0.0022 | [https://dataguru.cc/apis/linkedin-job/](https://dataguru.cc/apis/linkedin-job/) |
| [LinkedIn Post](#linkedin-post) | Scrape a public LinkedIn post or Pulse article for text, author, timestamp and reaction counts when available. | $0.0022 | [https://dataguru.cc/apis/linkedin-post/](https://dataguru.cc/apis/linkedin-post/) |
| [LinkedIn Profile](#linkedin-profile) | Scrape a public LinkedIn profile for identity, about text, experience, education and published articles. | $0.0025 | [https://dataguru.cc/apis/linkedin-profile/](https://dataguru.cc/apis/linkedin-profile/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/linkedin-scraper-api.git
cd linkedin-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py linkedin-company
```

## Examples

Every example covers all 4 LinkedIn APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O linkedin.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### LinkedIn Company

Scrape a LinkedIn company page for name, website, industry, headquarters, size, employee count and affiliated pages.

- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/company`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/linkedin-company/
- Documentation: https://dataguru.cc/documentation/linkedin-company/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | LinkedIn company URL or vanity slug, e.g. https://www.linkedin.com/company/stripe |

**Response fields:** `company_page`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/company" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.linkedin.com/company/stripe"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "company_page": {
    "vanity_name": "string",
    "official_company_name": "string",
    "website": "string",
    "industry": "string",
    "headquarters_address": "string",
    "founded_year": 0,
    "company_type": "string",
    "company_size_bracket": "string",
    "exact_employee_count_on_linkedin": 0,
    "follower_count": 0,
    "employee_headcount_growth_rate_pct": 0.0,
    "specialties": [
      "string"
    ],
    "affiliated_pages": [
      "string"
    ],
    "slogan": "string",
    "description": "string",
    "logo_url": "https://example.com/...",
    "url": "https://example.com/..."
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Company",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### LinkedIn Job

Scrape a LinkedIn job posting for title, company, location, workplace type, seniority, employment type, applicants, compensation and description.

- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/job`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/linkedin-job/
- Documentation: https://dataguru.cc/documentation/linkedin-job/

This API needs a real input value: replace the placeholder in the examples, then run it by name.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `job_url` | string | yes | LinkedIn job URL or numeric job id, e.g. https://www.linkedin.com/jobs/view/3984521781 |

**Response fields:** `job_board_posting`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/job" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_url": "https://www.linkedin.com/jobs/view/<job-id>"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "job_board_posting": {
    "job_id": "1234567890",
    "job_title": "string",
    "company_name": "string",
    "company_url": "https://example.com/...",
    "workplace_type": "string",
    "job_location": "string",
    "posted_date": "2026-01-01T12:00:00Z",
    "applicant_count": 0,
    "seniority_level": "string",
    "employment_type": "string",
    "job_function": "string",
    "industries": "string",
    "compensation_range": {
      "currency": "USD",
      "base_salary_min": 0,
      "base_salary_max": 0
    },
    "job_description_text": "string",
    "url": "https://example.com/..."
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Job",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### LinkedIn Post

Scrape a public LinkedIn post or Pulse article for text, author, timestamp and reaction counts when available.

- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/post`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/linkedin-post/
- Documentation: https://dataguru.cc/documentation/linkedin-post/

This API needs a real input value: replace the placeholder in the examples, then run it by name.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `post_url` | string | yes | LinkedIn post, feed update, or pulse article URL. |

**Response fields:** `feed_and_articles`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.linkedin.com/posts/<post-slug>"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "feed_and_articles": {
    "headline": "string",
    "post_text": "string",
    "author_profile": "string",
    "author_profile_url": "https://example.com/...",
    "timestamp": "2026-01-01T12:00:00Z",
    "reaction_breakdown": {
      "likes": 0,
      "loves": 0,
      "insightful": 0,
      "curious": 0
    },
    "comment_count": 0,
    "share_count": 0,
    "comment_thread": [
      {
        "author": "string",
        "text": "string",
        "replies": [
          {}
        ]
      }
    ],
    "poll": {
      "question": "string",
      "vote_distributions": [
        {
          "option": "string",
          "votes": 0
        }
      ]
    },
    "url": "https://example.com/..."
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### LinkedIn Profile

Scrape a public LinkedIn profile for identity, about text, experience, education and published articles.

- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/profile`
- Price: $0.0025 per successful request ($2.50 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/linkedin-profile/
- Documentation: https://dataguru.cc/documentation/linkedin-profile/

This API needs a real input value: replace the placeholder in the examples, then run it by name.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public LinkedIn profile URL or vanity slug, e.g. https://www.linkedin.com/in/williamhgates |

**Response fields:** `url`, `personal_profile`, `career_timeline`, `skills_and_endorsements`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://www.linkedin.com/in/<profile>"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "url": "https://example.com/...",
  "personal_profile": {
    "public_identifier": "string",
    "urn": "string",
    "full_name": "string",
    "headline": "string",
    "current_location": "string",
    "industry": "string",
    "summary": "string",
    "profile_picture_url": "https://example.com/...",
    "background_banner_url": "https://example.com/...",
    "contact_details": {
      "public_email": "user@example.com",
      "phone_numbers": [
        "string"
      ],
      "websites": [
        "string"
      ],
      "website_entries": [
        {
          "label": "string",
          "url": "https://example.com/..."
        }
      ],
      "twitter_handle": "string",
      "linkedin_profile_url": "https://example.com/...",
      "address": "string",
      "birthday": "string",
      "instant_messengers": [
        {
          "handle": "string",
          "provider": "string"
        }
      ]
    },
    "follower_count": 0,
    "connection_count": 0,
    "connection_degree": "string"
  },
  "career_timeline": {
    "work_experience": [
      {
        "job_title": "string",
        "company_name": "string",
        "company_url": "https://example.com/...",
        "start_date": "2026-01-01T12:00:00Z",
        "end_date": "2026-01-01T12:00:00Z",
        "duration": "string",
        "location": "string",
        "description_bullets": [
          "string"
        ]
      }
    ],
    "education": [
      {
        "school_name": "string",
        "degree": "string",
        "field_of_study": "string",
        "start_year": 0,
        "end_year": 0,
        "grade": "string",
        "activities": "string"
      }
    ]
  },
  "skills_and_endorsements": {
    "skills": [
      {
        "skill_name": "string",
        "endorsement_count": 0
      }
    ],
    "certifications": [
      {
        "name": "string",
        "credential_id": "1234567890",
        "issued_date": "2026-01-01T12:00:00Z",
        "issuing_authority": "string"
      }
    ],
    "licenses": [
      {}
    ],
    "volunteer_experience": [
      {
        "role": "string",
        "organization": "string",
        "duration": "string"
      }
    ],
    "languages": [
      "string"
    ],
    "projects": [
      {
        "name": "string",
        "start_date": "2026-01-01T12:00:00Z",
        "end_date": "2026-01-01T12:00:00Z",
        "description": "string"
      }
    ],
    "organizations": [
      {
        "name": "string",
        "role": "string"
      }
    ],
    "services": [
      "string"
    ],
    "recommendations": [
      {
        "author": "string",
        "text": "string"
      }
    ],
    "published_articles": [
      "string"
    ],
    "patents": [
      "string"
    ],
    "honors_awards": [
      "string"
    ]
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
