.PHONY: install test run clean lint coverage help

help:
	@echo "Available commands:"
	@echo "  make install   - Install dependencies"
	@echo "  make test      - Run tests"
	@echo "  make run       - Run the application"
	@echo "  make clean     - Clean up generated files"
	@echo "  make lint      - Run linters"
	@echo "  make coverage  - Run tests with coverage report"

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

run:
	python app.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -f .coverage
	rm -f app.db

lint:
	flake8 app.py tests/
	pylint app.py || true

coverage:
	pytest tests/ --cov=app --cov-report=html --cov-report=term
	@echo "Coverage report generated in htmlcov/index.html"

venv:
	python3.8 -m venv venv
	@echo "Virtual environment created. Activate with: source venv/bin/activate"
