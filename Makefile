.PHONY: validate test judge-invalid completion-invalid coverage benchmark

validate:
	python scripts/validate_repo.py
	python scripts/validate_handoff.py examples/a2a-handoff-example.json
	python scripts/validate_completion.py examples/completion-report-example.json

test:
	python -m unittest discover -s tests

judge-invalid:
	-python scripts/validate_handoff.py examples/invalid-transition-example.json

completion-invalid:
	-python scripts/validate_completion.py examples/bad-completion-report-example.json

coverage:
	coverage run -m unittest discover -s tests
	coverage report

benchmark:
	python scripts/benchmark.py
