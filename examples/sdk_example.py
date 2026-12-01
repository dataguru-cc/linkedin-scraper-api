"""LinkedIn scraper API: DataGuru Python SDK example.

Runs DataGuru's LinkedIn APIs and prints the JSON they return:
  - LinkedIn Company: $0.0022 per successful request ($2.20 per 1,000)
  - LinkedIn Job: $0.0022 per successful request ($2.20 per 1,000)
  - LinkedIn Post: $0.0022 per successful request ($2.20 per 1,000)
  - LinkedIn Profile: $0.0025 per successful request ($2.50 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py linkedin-company
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def linkedin_company(dg):
    """LinkedIn Company: Scrape a LinkedIn company page for name, website, industry, headquarters, size, employee count and affiliated pages."""
    return dg.call(
        "linkedin-company",
        company_url="https://www.linkedin.com/company/stripe",
    )


def linkedin_job(dg):
    """LinkedIn Job: Scrape a LinkedIn job posting for title, company, location, workplace type, seniority, employment type, applicants, compensation and description."""
    # Replace the placeholder with a real value before running.
    return dg.call(
        "linkedin-job",
        job_url="https://www.linkedin.com/jobs/view/<job-id>",
    )


def linkedin_post(dg):
    """LinkedIn Post: Scrape a public LinkedIn post or Pulse article for text, author, timestamp and reaction counts when available."""
    # Replace the placeholder with a real value before running.
    return dg.call(
        "linkedin-post",
        post_url="https://www.linkedin.com/posts/<post-slug>",
    )


def linkedin_profile(dg):
    """LinkedIn Profile: Scrape a public LinkedIn profile for identity, about text, experience, education and published articles."""
    # Replace the placeholder with a real value before running.
    return dg.call(
        "linkedin-profile",
        profile_url="https://www.linkedin.com/in/<profile>",
    )


EXAMPLES = {
    "linkedin-company": linkedin_company,
    "linkedin-job": linkedin_job,
    "linkedin-post": linkedin_post,
    "linkedin-profile": linkedin_profile,
}
DEFAULT = ['linkedin-company']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
