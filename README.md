# Automotive

Premium Global Automotive Publication. Everything Automotive. Explained.

Static generated launch site covering cars, reviews, buying guides, comparisons, maintenance, repairs, electric vehicles, hybrids, technology, performance, modifications, safety, tires, brands, industry, motorsports, history, ownership, regulations and future mobility.

## Run locally
```bash
cd ~/workspace/automotive
python3 generate.py
python3 -m http.server 8765
```
Open http://localhost:8765/

## Publishing
Content data lives in `data.py`. Templates and generation live in `generate.py`. Regenerate after edits, run QA checks, commit, and push to GitHub. Vercel deploys production from the linked GitHub repository.

## Architecture
Launch: Python static generation, HTML, CSS, vanilla JavaScript, localStorage tools.
Documented server phase: Next.js, React, TypeScript, Tailwind CSS, PostgreSQL, Prisma, secure session authentication, roles Administrator, Editor, Author, Contributor. See `docs/CMS_DATABASE.md` and `prisma/schema.prisma`.

## Honest pending items
Server CMS, PostgreSQL, authentication, newsletter delivery, GA4, Search Console verification, AdSense, custom domain and verified vehicle specification database require owner credentials, IDs or data sources. They are not faked in this launch.

## Editorial rules
No fabricated specifications, prices, ratings, statistics, road test claims, testimonials or expert quotes. Market, model year and trim differences are labelled. Em dash count target is 0.
