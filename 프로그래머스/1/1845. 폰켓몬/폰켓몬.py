def solution(nums):
    dict1 = {}
    for x in nums:
        dict1[x] = dict1.get(x, 0) + 1 
    answer = len(dict1.keys())
    if len(nums)/2 < answer:
        answer = len(nums)/2
    else:
        pass
    return answer