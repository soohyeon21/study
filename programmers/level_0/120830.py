# 120830
# 양꼬치

def solution(n, k):
    answer = n*12000 + max(0, k-n//10)*2000
    return answer
