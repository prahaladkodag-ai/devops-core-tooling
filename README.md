\# devops-core-tooling



\[!\[CI](https://github.com/prahaladkodag-ai/devops-core-tooling/actions/workflows/ci.yml/badge.svg)](https://github.com/prahaladkodag-ai/devops-core-tooling/actions/workflows/ci.yml)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

!\[Python](https://img.shields.io/badge/python-3.11-blue.svg)



A lightweight Python toolkit that standardises configuration, authentication,

logging and dashboards for our DevOps automation scripts.



\## Table of contents

\- \[Architecture](#architecture)

\- \[Getting started](#getting-started)

\- \[Usage](#usage)

\- \[Testing](#testing)

\- \[Contributing](#contributing)

\- \[License](#license)



\## Architecture



`main.py` is the entrypoint. It reads settings from `config.py`, which feed

the `auth`, `logger` and `dashboard` modules.



<!-- TODO: replace with system diagram -->

!\[System architecture diagram](docs/images/architecture.png)



| Module | Responsibility |

|---|---|

| `config.py` | Central feature settings |

| `auth.py` | Authentication (mock in v1.0.0) |

| `logger.py` | Logging setup |

| `dashboard.py` | User deployment summary |



\## Getting started



\### Prerequisites

\- Python 3.11+

\- Git



\### Installation

```bash

git clone https://github.com/prahaladkodag-ai/devops-core-tooling.git

cd devops-core-tooling

python -m venv .venv

source .venv/bin/activate        # Windows (Git Bash): source .venv/Scripts/activate

pip install -r requirements.txt

```



\### Environment setup

Create a `.env` file for local secrets. It is git-ignored and must never be committed.



\## Usage

```python

from dashboard import get\_dashboard



print(get\_dashboard("alice", \["d1", "d2"]))

\# {'user': 'alice', 'total': 2, 'latest': 'd2'}

```

```bash

python main.py

```



\## Testing

```bash

python -m pytest -q

python -m flake8 .

```



\## Contributing

Contributions are welcome. Fork the repo, branch from `main`

(`feature/<name>`), use conventional commits, and open a pull request.

CI must pass and one approval is required before merging. Please follow our

\[Code of Conduct](CODE\_OF\_CONDUCT.md).



\## License

Distributed under the MIT License. See \[LICENSE](LICENSE).

git add README.md

git commit -m "docs: rewrite README to engineering standard"

git push



