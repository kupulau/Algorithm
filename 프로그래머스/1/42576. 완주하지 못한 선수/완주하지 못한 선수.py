def solution(participant, completion):
    runners = {}
    for x in participant:
        if x not in runners.keys():
            runners[x] = 1
        else:
            runners[x] += 1
    for x in completion:
        if x in runners.keys():
            runners[x] -= 1
    answer = [k for k, v in runners.items() if v!=0]
    answer = str(answer[0])
    return answer