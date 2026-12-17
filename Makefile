.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1022 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1022 demo
grafico:
	./bin/ara1022 grafico assets/grafico.svg
serve:
	./bin/ara1022 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1022 grafico /tmp/ara1022-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1022-grafico-check.svg
	./bin/ara1022 demo > /dev/null
	./bin/ara1022 atlas exemplo/neighborhoods.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
