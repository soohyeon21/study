# 120840
# 구슬을 나누는 경우의 수

# help(prod) # prod(iterable, /, *, start=1)
# / # 위치 전용(positional-only) # '/' 앞의 매개변수는 이름을 붙여서 넘길 수 없음. 순서대로만 넣어야 함.
# * # 키워드 전용(keyword-only)  # '*' 뒤의 매개변수는 반드시 이름을 붙여서 넘겨야 함.

from math import prod
from functools import reduce # (balls, share)=(1, 1)인 경우 고려!

def nCk(n, k):
    k = min(k, n-k)
    numerator = prod([x for x in range(n-k+1, n+1)])
    denominator = reduce(lambda x,y:x*y, [d for d in range(1, k+1)], 1)
    return numerator // denominator

def solution(balls, share):
    return nCk(balls, share)
