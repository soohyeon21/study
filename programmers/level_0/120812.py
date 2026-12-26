# 120812
# 최빈값 구하기

from collections import defaultdict

def solution(array):
    cbin = defaultdict(int)
    for num in array:
        cbin[num] += 1
    
    answer = 0
    if (list(cbin.values()).count(max(cbin.values())) > 1):
        answer = -1
    else:
        answer = sorted(cbin.items(), key=lambda x:-x[1])[0][0]

    return answer
