.PHONY: all check
all:
	python3 tools/gen.py links.tsv docs
check: all
	git diff --exit-code docs
