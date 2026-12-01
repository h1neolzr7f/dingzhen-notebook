.PHONY: test bench cli clean

test:
	pytest -q

bench:
	python3 scripts/bench_core.py

cli:
	python3 -m apps.desktop.main --help

clean:
	rm -rf .pytest_cache build dist *.egg-info
