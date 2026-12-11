\# Changelog



All notable changes to this project are documented here.

This project follows \[Semantic Versioning](https://semver.org) and

\[Keep a Changelog](https://keepachangelog.com).



\## \[1.0.0] - 2026-12-11



\### BREAKING CHANGES

\- `FEATURE\_SETTINGS` in `config.py` is now a nested dictionary keyed by

&#x20; feature (`auth`, `logging`). Code reading the old flat keys must migrate.

\- Minimum supported Python version is now 3.11.



\### Added

\- Mock authentication module (`auth.authenticate`).

\- Logging module (`logger.get\_logger`) with configurable level and format.

\- User dashboard summary (`dashboard.get\_dashboard`).

\- GitHub Actions CI running flake8 and pytest on every push and pull request.

\- Professional README with badges, architecture overview and setup guide.



\### Fixed

\- Corrected the `\_\_name\_\_` check in `main.py` that caused a flake8 F821 failure.

\- Resolved the `config.py` merge conflict between the auth and logging features.

\- Secrets and build artifacts (`.env`, `\_\_pycache\_\_/`) are now git-ignored.



\### Upgrade notes

Move any flat settings under their feature key, for example

`{"token\_ttl": 3600}` becomes `{"auth": {"token\_ttl": 3600}}`.

