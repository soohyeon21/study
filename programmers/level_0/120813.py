# 120813
# 짝수는 싫어요

def solution(n):
    answer = [num for num in range(n+1) if (num%2 == 1)]
    return answer
