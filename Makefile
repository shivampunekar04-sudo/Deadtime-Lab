CFLAGS = -std=c11 -Wall -Wextra -Werror -O2
.PHONY: check
check: exhaustive boundary demo
	./exhaustive
	./boundary
	./demo > actual.csv
	diff -u example.csv actual.csv
demo exhaustive boundary: %: %.c gate.c gate.h
	$(CC) $(CFLAGS) gate.c $< -o $@
