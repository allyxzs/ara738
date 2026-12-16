.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara738 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara738 demo

grafico:
	./bin/ara738 grafico assets/grafico.svg

serve:
	./bin/ara738 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara738 grafico /tmp/ara738-grafico-check.svg
	diff assets/grafico.svg /tmp/ara738-grafico-check.svg
	./bin/ara738 demo > /dev/null
	./bin/ara738 validar exemplo/tela.json > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
