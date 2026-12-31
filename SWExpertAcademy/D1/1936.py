# 1936
# 1대1 가위바위보

a, b = map(int, input().split())

win = 'B'
if ((a, b) in [(1, 3), (2, 1), (3, 2)]):
    win = 'A'

print(win)
