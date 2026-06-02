.PHONY: install test lint format clean run

install:
	pip install -r requirements-dev.txt

run:
	python main.py

test:
	pytest tests/ -v --tb=short

lint:
	flake8 src/ tests/ main.py
	mypy src/

format:
	black src/ tests/ main.py
	isort src/ tests/ main.py

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name ".pytest_cache" -delete
	rm -rf logs/*.log
