CC = gcc
CFLAGS = -Wall -Wextra -Werror -pedantic -std=c11 -g

all: hello sum

hello: hello.c
	$(CC) $(CFLAGS) hello.c -o hello

sum: sum.c
	$(CC) $(CFLAGS) sum.c -o sum

clean:
	rm -f hello hello_manual sum *.i *.o *.s

.PHONY: all clean
