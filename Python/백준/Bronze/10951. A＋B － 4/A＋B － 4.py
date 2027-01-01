#3일차/빠른 입출력

import sys

result = []

for line in sys.stdin:
    a, b = map(int, line.split())
    result.append(str(a+b))
print("\n".join(result))