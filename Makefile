.PHONY: install test lint typecheck clean

install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	pytest --cov=services --cov=utils --cov=config

lint:
	ruff check .

typecheck:
	mypy .

clean:
	rm -rf .pytest_cache .mypy_cache __pycache__
	find . -name "*.pyc" -delete
