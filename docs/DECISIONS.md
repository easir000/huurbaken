# Design & Architecture Decisions

## Why Flask over Django?
- 24-hour deadline → Flask ships faster
- Marketing site, not complex app → Django's ORM/admin is overkill

## Why Tailwind CDN?
- Ship > perfect. Build step adds config time for marginal gain.

## Why SQLite?
- Lead volume for MVP: <100/day → SQLite handles this easily
- Zero ops overhead for a 24-hour project
