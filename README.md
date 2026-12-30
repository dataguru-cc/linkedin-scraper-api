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
- Rate limit: 100 requests/minute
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
    "vanity_name": "hubspot",
    "official_company_name": "HubSpot",
    "website": "https://hubspot.com",
    "industry": "Software Development",
    "headquarters_address": "Cambridge, Massachusetts",
    "founded_year": 2006,
    "company_type": "Public Company",
    "company_size_bracket": "5,001-10,000 employees",
    "exact_employee_count_on_linkedin": 15036,
    "follower_count": 1799554,
    "employee_headcount_growth_rate_pct": "",
    "specialties": [
      "inbound marketing",
      "marketing",
      "internet marketing",
      "online marketing",
      "web marketing"
    ],
    "affiliated_pages": [
      "HubSpot For Startups",
      "HubSpot for Developers",
      "CX Spotlight",
      "HubSpot Help",
      "Inbound.org Career Center"
    ],
    "slogan": "The agentic customer platform to scale your business.",
    "description": "HubSpot is a leading agentic customer platform that provides software and support to help businesses grow better. Our platform includes marketing, sales, service, and website management products that start free and scale to meet our customers’ needs at any stage of growth. Today, thousands of customers around the world use our powerful and easy-to-use tools and integrations to attract, engage…",
    "logo_url": "https://media.licdn.com/dms/image/v2/C4D0BAQF8H-SLmMDZlA/company-logo_200_200/company-logo_200_200/0/1646683330132/hubspot_logo?e=2147483647&v=beta&t=pXw0UYR09FB2Ui4cZJFBH0fusw61I3sH1lgXU8YU5Rg",
    "url": "https://www.linkedin.com/company/hubspot"
  },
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
- Rate limit: 100 requests/minute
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
    "job_id": "4472384142",
    "job_title": "",
    "company_name": "Scribe",
    "company_url": "https://www.linkedin.com/company/scribehow",
    "workplace_type": "",
    "job_location": "San Francisco, CA",
    "posted_date": "1 week ago",
    "applicant_count": 200,
    "seniority_level": "Not Applicable",
    "employment_type": "Full-time",
    "job_function": "",
    "industries": "Software Development",
    "compensation_range": {
      "currency": "USD",
      "base_salary_min": 140000,
      "base_salary_max": 165000
    },
    "job_description_text": "About Scribe\n\nScribe is where exceptional people come to do the best work of their careers. More than 94% of the Fortune 500 use Scribe to own their specialized intelligence: the unique way their teams work, decide, and get things done. Our Specialized Intelligence platform automatically captures how work happens and turns it into a living asset for people and AI agents.\n\nWe're growing fast…",
    "url": "https://www.linkedin.com/jobs/view/4472384142"
  },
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
- Rate limit: 100 requests/minute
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
    "headline": "Leadership Tomorrow Develops Sector-Savvy Leaders for Regional Challenges",
    "post_text": "Housing affordability, climate resilience, public safety: our region's toughest challenges need leaders who can work across sectors. Since 1982, Leadership Tomorrow has developed those leaders, with a network of more than 4,000 people. We close the series with one of our own.\n\nMicrosoft's Nykeesha spent four and a half months working full time on our 2017 Giving Campaign and now serves on the…",
    "author_profile": "microsoft",
    "author_profile_url": "https://www.linkedin.com/in/jorailaurenceo",
    "timestamp": "",
    "reaction_breakdown": {
      "likes": 187,
      "loves": "",
      "insightful": "",
      "curious": ""
    },
    "comment_count": 30,
    "share_count": "",
    "comment_thread": [
      {
        "author": "Jorai Laurenceo",
        "text": "The leaders a city really needs usually learn the job somewhere other than their day job.\n⠀\nMicrosoft letting someone spend months on a giving campaign full time is how that starts.",
        "replies": []
      },
      {
        "author": "Abdul Ali T P",
        "text": "As a founder who works with startup communities, I believe strong ecosystems are built by people who give their time before they get anything back. Programs like Leadership Tomorrow turn that mindset into lasting impact. Inspiring example of cross-sector leadership.",
        "replies": []
      }
    ],
    "poll": "",
    "url": "https://www.linkedin.com/posts/microsoft_housing-affordability-climate-resilience-activity-7533220808010174464--_aR"
  },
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
- Rate limit: 100 requests/minute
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
  "personal_profile": {
    "public_identifier": "reidhoffman",
    "urn": "",
    "full_name": "Reid Hoffman",
    "headline": "My current priority is investing in and building with AI to benefit humanity.",
    "current_location": "United States",
    "industry": "",
    "summary": "My current priority is investing in and building with AI to benefit humanity. Recently…",
    "profile_picture_url": "https://media.licdn.com/dms/image/v2/D5603AQHW7wKzPb3DAg/profile-displayphoto-shrink_200_200/profile-displayphoto-shrink_200_200/0/1718216204174?e=2147483647&v=beta&t=_CCpDriOmxYQ2dvuyVwU7D63RyTduLzslIJTP75N9eQ",
    "background_banner_url": "https://media.licdn.com/dms/image/v2/D4D16AQFCaHSy0bruvQ/profile-displaybackgroundimage-shrink_200_800/B4DZ_Y6OsjI4AQ-/0/1786050571455?e=2147483647&v=beta&t=eZj9g3rJdy_KaNXM_P2JBZCr0XYNAssMpqNESiEmIrU",
    "contact_details": {
      "public_email": "",
      "phone_numbers": [],
      "websites": [
        "https://www.superagency.ai/"
      ],
      "website_entries": [
        {
          "label": "Other",
          "url": "https://www.superagency.ai/"
        }
      ],
      "twitter_handle": "",
      "linkedin_profile_url": "https://www.linkedin.com/in/reidhoffman",
      "address": "United States, US",
      "birthday": "",
      "instant_messengers": []
    },
    "follower_count": 2807765,
    "connection_count": 500,
    "connection_degree": ""
  },
  "career_timeline": {
    "work_experience": [
      {
        "job_title": "",
        "company_name": "Inflectionai",
        "company_url": "https://www.linkedin.com/company/inflectionai",
        "start_date": "",
        "end_date": "",
        "duration": "",
        "location": "Palo Alto, California, United States",
        "description_bullets": []
      },
      {
        "job_title": "",
        "company_name": "Greylock Partners",
        "company_url": "https://www.linkedin.com/company/greylockpartners",
        "start_date": "",
        "end_date": "",
        "duration": "",
        "location": "Seattle, Washington, United States",
        "description_bullets": []
      }
    ],
    "education": [
      {
        "school_name": "Università degli Studi di Perugia",
        "degree": "",
        "field_of_study": "",
        "start_year": 2024,
        "end_year": 2024,
        "grade": "",
        "activities": ""
      }
    ]
  },
  "skills_and_endorsements": {
    "skills": [],
    "certifications": [],
    "licenses": [],
    "volunteer_experience": [],
    "languages": [],
    "projects": [],
    "organizations": [],
    "services": [],
    "recommendations": [
      {
        "author": "Mike Maples, Jr",
        "text": "One of the finest people I’ve ever known in business or any field. An exemplar of Silicon Valley at its best. Many know Reid for his success and talent, but he is an equally great person. A rare example of someone who can engage in a discussion and set his ego and self-interest completely aside. Many would like to think they can do this as well, but Reid is as good as I have seen when it comes to…"
      },
      {
        "author": "Mike Maples, Jr",
        "text": "In spite of his achievements and respect in the tech industry, Reid was one of the first people who spent time with me when I moved to Silicon Valley. As a former enterprise software entrepreneur, I learned a ton from him about what it takes to succeed in the consumer side of things. Since that time I have come to learn that he is an even better person than businessman....he is one of the few…"
      }
    ],
    "published_articles": [
      "The AI Night Shift",
      "Going deep on China",
      "Humanity, society, industry.",
      "Invention isn't the only bottleneck",
      "What can we do if the economy grows?"
    ],
    "patents": [],
    "honors_awards": [
      "Sigillum Magnum",
      "Member, Academy of Arts and Sciences",
      "Marshall Medal",
      "CBE",
      "Global Benefactor"
    ]
  },
  "url": "https://www.linkedin.com/in/reidhoffman",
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
