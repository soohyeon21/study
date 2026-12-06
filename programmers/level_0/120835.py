# 120835
# 진료 순서 정하기

# list.index(element) # O(n)

def solution(emergency):
    n_emer = [[val, idx] for idx, val in enumerate(emergency)]
    n_emer.sort(key=lambda x:-x[0])
    for i in range(len(emergency)):
        n_emer[i].append(i+1)
    n_emer.sort(key=lambda x:x[1])
    
    return [each[2] for each in n_emer]
