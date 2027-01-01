#3일차 / 빠른 입력과 출력

import sys
input = sys.stdin.readline

a = int(input())
result = []

for _ in range(a):
    b, c = map(int, input().split())
    result.append(str(b+c))

    # print(b+c)

print("\n".join(result))