# Cross-platform validation follow-up

## Plan before changes

Keep all seven Java sources and the catalog byte-identical. Add read-only hosted Windows and Linux checks with a pinned official JDK installer. Extend the disposable console check to cover valid and invalid searches, sorting, restoration, a synthetic book add/remove cycle, and restart persistence. Do not add a build framework or modify the historical 2022 domain rules.

## Research

- https://github.com/actions/setup-java documents explicit JDK/distribution selection on hosted runners.
- https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs documents independent operating-system jobs.
- https://docs.python.org/3/library/tempfile.html documents automatic temporary directory cleanup; all catalog writes remain inside that directory.

The hosted matrix verifies runtime portability, not a specific owner's Windows folder or restored private data. No deployment or credentials are involved.
