def solution(array, commands):
    answer = []
    for x in commands:
        i, j, k = x[0], x[1], x[2]
        temp = array[i-1: j]
        temp.sort()
        answer.append(temp[k-1])
    return answer