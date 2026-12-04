# 120837
# 개미 군단

def solution(hp):
    answer = 0
    for much in [5, 3, 1]:
        answer += hp//much
        hp %= much
    return answer
