import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        n = int(data[idx])
        m = int(data[idx + 1])
        idx += 2
        
        layers = []
        for _ in range(n):
            s = data[idx]
            idx += 1
            mask = int(s.replace('#', '1').replace('.', '0'), 2)
            layers.append((mask.bit_count(), mask))
        
        layers.sort()
        
        ok = True
        for i in range(1, n):
            prev_mask = layers[i - 1][1]
            cur_mask = layers[i][1]
            if (prev_mask & cur_mask) != prev_mask:
                ok = False
                break
                
        out.append("YES" if ok else "NO")
        
    print('\n'.join(out))

solve()