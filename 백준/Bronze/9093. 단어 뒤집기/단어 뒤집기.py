t = int(input())

for _ in range(t):
    sentence = input().strip()
    for x in sentence.split():
        print(x[::-1], end=' ')
    print()