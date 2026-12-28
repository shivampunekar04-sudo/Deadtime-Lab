.PHONY: timing-check
timing-check:
	python3 -m unittest discover -v
	$(MAKE) -B check
