# CMS and Database Setup

## Target stack
Next.js, React, TypeScript, Tailwind CSS, PostgreSQL, Prisma, secure session authentication, object storage or image CDN, Vercel hosting.

## Roles
- Administrator: full system, users, settings, redirects, publishing
- Editor: review, schedule, publish, taxonomy, homepage features
- Author: create and edit own drafts, submit for review
- Contributor: create drafts only, no publishing

## Database setup
1. Create PostgreSQL database with owner credentials.
2. Copy `.env.example` to `.env.local` in the server app and set real values. Never commit secrets.
3. Run Prisma migrate and seed taxonomy, glossary and article metadata.
4. Create first Administrator through a one time secure setup flow, then disable open registration.
5. Configure media storage, newsletter provider, analytics and consent before enabling those features.

## Integration layer in static launch
Generated search index, structured data files, sitemap, local studio planner and documented Prisma schema prepare migration without faking server behaviour.
