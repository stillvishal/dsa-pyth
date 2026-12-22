t = int(input())

for _ in range(t):
    n, s = map(int, input().split())
    min_sum = n * (n + 1) // 2
    if s < min_sum:
        print(-1)
        continue
        
    base = n * (n - 1) // 2
    x = (s - base) // n
    rem = (s - base) % n
    ans = [x + i for i in range(n)]
    for i in range(n - rem, n):
        ans[i] += 1
        
    print(*ans)