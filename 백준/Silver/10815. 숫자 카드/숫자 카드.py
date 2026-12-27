n = int(input())
list1 = set(input().split())    
m = int(input())
for x in input().split():
    if x in list1:
        print(1, end=' ')
    else:
        print(0, end=' ')