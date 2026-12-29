def solution(arr):
    from collections import deque
    dq = deque(arr)
    first = dq.popleft()
    answer = [first]
    for _ in range(len(dq)):
        x = dq.popleft()
        if x == answer[-1]:
            pass
        else:
            answer.append(x)
    return answer