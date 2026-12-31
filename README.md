# Website Contact & DNS Analyzer

A Python command-line tool that checks the public contact addresses and DNS
records of websites you own or are permitted to analyze, and writes a CSV.

## Problem statement
Checking by hand which addresses a site exposes, and how its DNS is set up, is
slow and easy to get wrong.

## Objectives
- Find published contact addresses on a site.
- Report its A, MX and TXT records.
- Crawl politely and fail visibly.

## Features
- Same-site crawl (10 requests per site), contact-like pages first
- Obeys robots.txt and crawl delay; stops on HTTP 429
- Email filtering, role category and heuristic score
- Domain validation, 50-domain limit, permission flag
- CSV output protected against spreadsheet formulas

## Technology
Python 3.10+, asyncio, aiohttp, Beautiful Soup, dnspython, tldextract, pytest.

## Architecture
```mermaid
flowchart LR
  A[domains.txt] --> B[analyzer]
  B --> C[crawler] --> D[email_extractor]
  B --> E[dns_checker]
  B --> F[report_generator] --> G[CSV]
```

## Folder structure
```
main.py                 command line
src/analyzer.py         validation and orchestration
src/crawler.py          robots.txt, rate limit, page fetching
src/email_extractor.py  extraction, filtering, scoring
src/dns_checker.py      DNS lookups
src/report_generator.py CSV writing
tests/  examples/  docs/
```

## Installation
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Dependencies are listed in `requirements.txt`; test tools in `requirements-dev.txt`.

## Usage
Create `domains.txt` with sites you may analyze, then:
```bash
python main.py domains.txt --i-have-permission -o reports/report.csv
```

## Example input
```
example.com
example.org
```

## Example output
Synthetic data (see `examples/sample_report.csv`):

| Domain | Email | Category | Confidence | A_RECORD | MX_RECORD |
|---|---|---|---|---|---|
| example.com | info@example.com | info | 100 | 192.0.2.10 | mail.example.com. |

The file also has a `TXT_RECORD` column.

## Screenshots
_Placeholder: terminal run._
_Placeholder: CSV opened in a spreadsheet._

## Testing
```bash
pip install -r requirements-dev.txt
python -m pytest
```
Tests replace the network and DNS with fakes.

## Technical decisions
- A queue puts URLs containing words such as "contact" first, so a small page
  limit is spent on the most useful pages.
- The Public Suffix List (via tldextract) finds the root domain, so
  `shop.example.co.uk` belongs to `example.co.uk`.
- Regex lengths are bounded to keep matching time predictable.

## Error handling
Invalid domains are skipped with a warning. Network and DNS failures are logged.
A failed site does not stop the others. A bad input file exits with code 1.

## Limitations
- JavaScript-rendered content and obfuscated addresses are not read.
- Only domains with at least one accepted address appear in the CSV.
- Sites that redirect to a different root domain are not followed.
- The score is a heuristic, not proof that a mailbox exists.
- The report is written at the end, so cancelling loses the run.
- A permission flag records your confirmation; it cannot verify it.

## Security and responsible use
Only analyze sites you own or have permission to analyze, and follow their terms.
Email addresses can be personal data: collect only what you need, delete reports
when done, and do not use them for unsolicited marketing. Do not commit reports.

## Future improvements
Role-addresses-only option, per-domain status report, incremental saving.

## Skills demonstrated
Async programming, defensive input handling, polite crawling, mocked testing.

## License
MIT, chosen because it is short and permissive. See [LICENSE](LICENSE).

## Author
[Your Name] · GitHub: [link] · LinkedIn: [link]
