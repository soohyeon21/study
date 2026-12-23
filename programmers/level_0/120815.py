# 120815
# 피자 나눠 먹기 (2)

def gcf(a, b):
    while (b != 0):
        num = a%b
        a = b
        b = num
    return a

def lcm(a, b):
    return a*b // gcf(a, b)

def solution(n):
    pizza = lcm(6, n) // 6
    return pizza
