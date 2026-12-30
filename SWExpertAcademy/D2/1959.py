# 1959
# 두 개의 숫자열

t = int(input())

for tcase in range(1, t+1):
    n, m = map(int, input().split())
    ai = list(map(int, input().split()))
    bj = list(map(int, input().split()))

    short, long = ai, bj
    if (n > m):
        short = bj
        long = ai

    max_val = 0
    
    for move in range(abs(n-m)+1):
        tmp_val = 0
        for shrt_len in range(min(n, m)):
            tmp_val += short[shrt_len] * long[shrt_len+move]
        max_val = max(max_val, tmp_val)

    print(f"#{tcase} {max_val}")
