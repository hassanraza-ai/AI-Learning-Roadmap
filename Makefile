.PHONY: status next test check all

status:
	./run.sh status

next:
	./run.sh next

test:
	python3 -m unittest discover -s tests -v

check:
	python3 scripts/build_index.py --check
	python3 scripts/build_campaign.py --check

all:
	python3 scripts/build_index.py
	python3 scripts/build_campaign.py
	python3 -m unittest discover -s tests
