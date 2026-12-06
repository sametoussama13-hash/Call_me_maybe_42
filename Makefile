VENV = .venv
PYTHON = $(VENV)/bin/python3

install:
	@echo "Install dependencies..."
	@test -f pyproject.toml || uv init
	uv add --editable ./llm_sdk
	uv add pydantic numpy flake8 mypy
	uv sync

run:
	uv run $(PYTHON) -m src

debug:
	uv run $(Python) -m pdb src

lint: 
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy --warn-return-any --warn-unused-ignores --ignore-missing-imports \
	--disallow-untyped-defs --check-untyped-defs .

lint-strict: 
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy --strict .

clean:
	find . -name "__pycache__" -type d -exec rm -rd {} +
	find . -name "mypy_cache" -type d -exec rm -rd {} +
	find . -name ".mypy_cache" -type d -exec rm -rd {} +
	find . -name "*:Zone.Identifier" -type f -delete

fclean: clean
	rm -rf $(VENV)
	rm -f pyproject.toml
	rm -f uv.lock