#2일차 / if, elif

import sys
input = sys.stdin.readline

year = int(input())

if year % 4 != 0:
    print(0)
else:
    if year % 400 == 0:
        print(1)
    elif year % 100 == 0:
        print(0)
    else:
        print(1)