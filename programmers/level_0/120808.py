# 120808
# 분수의 덧셈

# 최종 결과에 대해서도 기약분수 처리 필요.

# 한꺼번에 곱해서 처리하는 아래와 같은 방법도 있음.
# 분자 = (n1*d2 + n2*d1) // gcf(d1,d2)
# 분모 = lcm(d1, d2)

def gcf(a, b):
    while (b != 0):
        num = a%b
        a = b
        b = num
    return a

def lcm(a, b):
    return a*b//gcf(a, b)

def solution(numer1, denom1, numer2, denom2):
    denom_lcm = lcm(denom1, denom2)
    numer_sum = (numer1 * denom_lcm//denom1) + (numer2 * denom_lcm//denom2)
    
    answer = [numer_sum//gcf(denom_lcm, numer_sum), denom_lcm//gcf(denom_lcm, numer_sum)]
    
    return answer
