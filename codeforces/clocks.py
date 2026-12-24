import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    t = int(data[0])
    count = 1
    out = []
    
    for _ in range(t):
        a = int(data[count])
        d = int(data[count + 1])
        l = int(data[count + 2])
        r = int(data[count + 3])
        k = int(data[count + 4])
        count += 5
        
        cur = a
        for i in range(k):
            if l <= cur <= r:
                cur = r + 1
            if i < k - 1:
                cur += d
                
        out.append(str(cur))
        
    print('\n'.join(out))

solve()