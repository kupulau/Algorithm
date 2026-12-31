def solution(n, lost, reserve):
    both = set(lost) & set(reserve)
    reserve = list(set(reserve)-both)   # 여벌의 체육복을 가져온 학생이 도난당했을 경우 대비
    lost = list(set(lost)-both)    # 여벌의 체육복을 가져온 학생은 도난당했더라도 남은 체육복 1벌을 입을 수 있음
    answer = n - len(lost)
    for x in sorted(lost):
        if x-1 in reserve:
            answer += 1
            reserve.remove(x-1)
            continue
        elif x+1 in reserve:
            answer += 1
            reserve.remove(x+1)
            continue
    #if answer > n:
    #    answer = n
    return answer