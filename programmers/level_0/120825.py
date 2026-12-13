# 120825
# 문자 반복 출력하기

def solution(my_string, n):
    answer = ''.join([letter*n for letter in my_string])
    return answer
