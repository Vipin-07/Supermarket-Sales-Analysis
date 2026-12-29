# Contributing to Supermarket Sales Analysis

Thanks for taking a look! Feedback, reproducible bug reports and thoughtful improvement proposals are welcome.

## Start here

- Suggest a clearer chart label, axis, or reproducibility check.
- Review documentation for the fixed-seed synthetic dataset and transaction-level clusters.
- Propose a test for missing values or duplicated invoices.

## Run and check the project

Use Python 3.12 and a virtual environment. Follow the repository [README](README.md) for the complete setup.

```bash
python -m pip install -r requirements.txt
python run_analysis.py
python -m unittest discover -s tests
```

## Report a problem or propose an improvement

1. Search the [existing issues](https://github.com/Vipin-07/Supermarket-Sales-Analysis/issues) to avoid duplicates.
2. Open a focused issue that describes what you tried, the expected result, what occurred, and the relevant operating system/browser or environment. Include a minimal example if possible.
3. Discuss the proposal with the maintainer before preparing a code change. Keep any agreed change focused, update the relevant documentation, and run the checks above before submitting it for review.

## Privacy and permissions

All project metrics describe synthetic data. Do not submit confidential retailer or customer datasets. This repository does not currently declare an open-source license; ask the maintainer about reuse and contribution terms before redistributing or submitting code. GitHub's public repository viewing/forking terms still apply. No credentials, private records or API keys should be included in any issue or pull request.
