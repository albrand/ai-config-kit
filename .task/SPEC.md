# Slug helper trims its text

**Cause.** `slug("  Hello World ")` keeps dashes for the outer spaces.

**Scope.** `scratch/slug.py`, `scratch/test_slug.py`. The PR's base is `scratch/watch-base`, not main.

**Acceptance.** Trimming works, and everything the base branch does still works. Both sides' tests are kept.

**Done command.** `cd scratch && python3 -m unittest test_slug`

## Attempts
- Attempt 1: conflict because both branches changed slug normalization and tests; merged both behaviors (trim plus underscore conversion), spec done command passed.
