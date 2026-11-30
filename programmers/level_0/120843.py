# 120843
# 공 던지기

def solution(numbers, k):
    idx = 0
    for throw in range(k-1):
        idx = (idx+2) % len(numbers)
    return numbers[idx]
