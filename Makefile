run:
	fastapi dev

serve:
	fastapi start

format:
	@ruff format .
	@ruff check --fix .

check:
	@ruff format --check .
	@ruff check .

pre-commit\:install:
	@pre-commit install

secret:
	@python -m src.core.scripts.gen_hmac_hash.py

admin:
	@python -m src.core.scripts.gen_admin_user
