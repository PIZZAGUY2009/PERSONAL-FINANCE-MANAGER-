# AI Personal Finance Manager 💰

A beginner-friendly personal finance dashboard built with Python and Streamlit. Record income and expenses, view monthly totals, explore spending by category, and receive simple smart-money insights.

## Features

- Add income and expense transactions.
- Categorize spending (food, transport, bills, education, and more).
- View monthly income, expenses, and net savings.
- See a chart of spending by category.
- Get explainable, rule-based money insights.
- Download your transaction history as CSV.
- Store transactions locally in `data/transactions.csv`.
- Run automated tests for the core finance functions.

> **About the AI:** This starter project uses transparent, rule-based financial insights rather than a hosted AI model. It works without an API key and keeps your data on your computer. It is an educational project, not professional financial advice.

## Requirements

- Python 3.9 or newer
- pip

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/PIZZAGUY2009/PERSONAL-FINANCE-MANAGER-.git
cd PERSONAL-FINANCE-MANAGER-

# 2. Create and activate a virtual environment
python -m venv .venv

# Windows PowerShell
.venv\\Scripts\\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the app
streamlit run app.py
```

The app opens in your browser. Use the sidebar to add your first transaction.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
PERSONAL-FINANCE-MANAGER-/
├── .github/workflows/tests.yml
├── data/.gitkeep
├── tests/test_finance.py
├── app.py
├── finance.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Privacy

- Transactions are saved locally in a CSV file.
- The app does not transmit transaction data to an external AI service.
- Do not commit personal financial records. The included `.gitignore` excludes the data CSV.

## Roadmap

- [ ] Monthly budget limits
- [ ] Import transactions from a CSV bank statement
- [ ] Optional AI API integration with user-provided key
- [ ] Export monthly reports

## Contributing

Issues and pull requests are welcome. Keep changes beginner-friendly and add tests for new finance logic.

## License

MIT — see [LICENSE](LICENSE).
