t = int(input())

for _ in range(t):
    s = input().strip()
    if s[-1] == 'L':
        print(-1)
        continue
    x = 1
    for ch in reversed(s):
        if ch == 'S':
            x = 2 * x + 1
        else:  # ch == 'L'
            x = x + 1
            
    print(x)