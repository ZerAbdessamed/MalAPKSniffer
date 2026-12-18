.PHONY: api test
api:
	uvicorn services.api_gateway.app.main:app --reload --host 0.0.0.0 --port 8080

test:
	python -m pytest -q
