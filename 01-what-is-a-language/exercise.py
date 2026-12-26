import sys

from language import PRINT

SHOUT = "shout"


def run(source):
    for line in source.splitlines():
        if line.startswith(PRINT + '("') and line.endswith('")'):
            print(line[len(PRINT) + 2:-2])
        elif line.startswith(SHOUT + '("') and line.endswith('")'):
            print(line[len(SHOUT) + 2:-2].upper())
        elif line:
            print("I don't understand:", line)


file_name = sys.argv[1]
source = open(file_name, encoding="utf-8").read()
run(source)
