# 12712
# 파리퇴치3

T = int(input())

for test_case in range(1, T + 1):
    n, m = map(int, input().split())
    fly = [list(map(int, input().split())) for _ in range(n)]

    max_fly = 0
    
    for r in range(n):
        for c in range(n):
##            # plus_case1)
##            plus = 0
##            for row in range(r-m+1, r+m):
##                if ((row != r) and (0 <= row < n)):
##                    plus += fly[row][c]
##            plus += sum(fly[r][max(0, c-m+1):c+m])
            # plus_case2)
            plus = fly[r][c]
            for far_p in range(1, m):
                pair_p = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for d_p in pair_p:
                    nx_p = c + far_p * d_p[0]
                    ny_p = r + far_p * d_p[1]
                    if ((0 <= nx_p < n) and (0 <= ny_p < n)):
                        plus += fly[ny_p][nx_p]
                
            # cross
            cross = fly[r][c]
            for far in range(1, m):
                pair = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
                for d in pair:
                    nx = c + far*d[0]
                    ny = r + far*d[1]
                    if ((0 <= nx < n) and (0 <= ny < n)):
                        cross += fly[ny][nx]

            max_fly = max(max_fly, plus, cross)

    print(f"#{test_case} {max_fly}")
