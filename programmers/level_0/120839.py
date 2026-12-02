# 120839
# 가위 바위 보

def solution(rsp):
    answer = ''
    for opp in rsp:
        if (opp == '2'):
            answer += '0'
        elif (opp == '0'):
            answer += '5'
        elif (opp == '5'):
            answer += '2'
    return answer
