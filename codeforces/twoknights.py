t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    M = max(a)
    if a[0] == M or a[-1] == M:
        print(M - 1)
    else:
        print(M - 2)