#1일차 / 곱셈식 알아내기

import sys
input = sys.stdin.readline

a = int(input())
b = int(input())

b_one = b % 100 % 10
b_ten = (b % 100 - b_one) // 10
b_hundred = (b - b_ten - b_one) // 100

print(a * b_one)
print(a * b_ten)
print(a * b_hundred)
print(a * b)