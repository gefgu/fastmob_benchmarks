"""Root conftest: make the synthetic fixtures (tests/synthetic_fixtures.py) available to benchmarks/tests/ too."""
pytest_plugins = ["tests.synthetic_fixtures"]
