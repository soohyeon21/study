# 1961
# 숫자 배열 회전

import sys

t = int(sys.stdin.readline())

for tcase in range(1, t+1):
    n = int(sys.stdin.readline())
    arr = [list(map(int, sys.stdin.readline().split())) for _ in range(n)]

    ## clockwise_90
    c90 = ['' for c1 in range(n)]
    for col1 in range(n):
        for row1 in reversed(range(n)):
            c90[col1] += str(arr[row1][col1])

    ## clockwise_180
    c180 = ['' for c2 in range(n)]
    for row2 in reversed(range(n)):
        c180[(n-1)-row2] = ''.join(map(str, arr[row2]))[::-1]

    ## clockwise_270
    c270 = ['' for c3 in range(n)]
    for col3 in reversed(range(n)):
        for row3 in range(n):
            c270[(n-1)-col3] += str(arr[row3][col3])

    print(f"#{tcase}")
    for order in range(n):
        for c_which in [c90, c180, c270]:
            print(c_which[order], end=' ')
        print()
