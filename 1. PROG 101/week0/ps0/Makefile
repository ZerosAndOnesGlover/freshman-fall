CC = gcc
CFLAGS = -Wall -Wextra -Werror -pedantic -std=c11 -g

all: hello info fixed

hello: hello.c
	$(CC) $(CFLAGS) -o hello hello.c

info: info.c
	$(CC) $(CFLAGS) -o info info.c

fixed: fixed.c
	$(CC) $(CFLAGS) -o fixed fixed.c

clean:
	rm -f hello info fixed *.o *.i *.s

.PHONY: all clean
