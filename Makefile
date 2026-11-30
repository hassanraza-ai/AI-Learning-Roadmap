.PHONY: status next blueprint test check all

status:
	./run.sh status

next:
	./run.sh next

blueprint:
	python3 scripts/build_curriculum.py

test:
	python3 -m unittest discover -s tests -v

check:
	python3 scripts/build_index.py --check
	python3 scripts/build_campaign.py --check
	python3 scripts/build_curriculum.py --check

all:
	python3 scripts/build_index.py
	python3 scripts/build_campaign.py
	python3 scripts/build_curriculum.py
	python3 -m unittest discover -s tests
