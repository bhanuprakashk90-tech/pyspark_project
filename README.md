# PySpark Project

A production-ready PySpark project template with a clean structure, tests, and CI-ready configuration.

---

## 📁 Project Structure

```
pyspark_project/
├── src/
│   ├── __init__.py
│   ├── spark_session.py      # SparkSession factory
│   ├── transformations.py    # DataFrame transformation helpers
│   └── utils.py              # Logging, env vars, date helpers
├── tests/
│   ├── conftest.py           # Shared pytest fixtures (SparkSession)
│   └── test_transformations.py
├── config/
│   └── app_config.yaml       # Application configuration
├── data/
│   ├── input/                # Raw input data (git-ignored)
│   └── output/               # Processed output data (git-ignored)
├── logs/                     # Application logs (git-ignored)
├── notebooks/                # Jupyter notebooks for exploration
├── main.py                   # Application entry point
├── setup.py
├── requirements.txt
├── requirements-dev.txt
├── Makefile
├── .env.example
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Java 8 or 11 (required by Spark)
- Apache Spark 3.5+

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd pyspark_project

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
make install
# or: pip install -r requirements-dev.txt

# Copy and configure environment variables
cp .env.example .env
```

---

## ▶️ Running the Application

```bash
make run
# or
python main.py
```

---

## 🧪 Running Tests

```bash
make test
# or
pytest tests/ -v
```

---

## 🧹 Linting & Formatting

```bash
make lint     # flake8 + mypy
make format   # black + isort
```

---

## ⚙️ Configuration

Edit `config/app_config.yaml` to adjust Spark settings, paths, and log levels.  
Sensitive values (credentials, endpoints) should go in `.env` — never commit this file.

---

## 📦 Key Dependencies

| Package | Purpose |
|---|---|
| `pyspark` | Distributed data processing |
| `pytest` | Unit testing |
| `pyyaml` | YAML config parsing |
| `python-dotenv` | `.env` file loading |
| `black` | Code formatting |
| `flake8` | Linting |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.
