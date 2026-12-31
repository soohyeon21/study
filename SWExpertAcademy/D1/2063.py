# 2063
# 중간값 찾기

n = int(input())

numbers = sorted(list(map(int, input().split())))

print(numbers[n//2])
