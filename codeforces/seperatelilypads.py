import heapq
import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    pq = list(freq.keys())
    heapq.heapify(pq)

    p2 = {}
    ans = 0
    while pq:
        pad = heapq.heappop(pq)
        count = freq[pad]

        if count > 1:
            jump_cnt = count - 1
            step = pad & -pad

            if step == pad:
                e = pad.bit_length() - 1
                p2[e] = p2.get(e, 0) + count
                continue

            ans = ans + jump_cnt
            target = pad + step
            if target not in freq:
                heapq.heappush(pq, target)
            freq[target] = freq.get(target, 0) + jump_cnt
        elif (pad & -pad) == pad:
            e = pad.bit_length() - 1
            p2[e] = p2.get(e, 0) + 1

    if p2:
        pq2 = list(p2.keys())
        heapq.heapify(pq2)
        while pq2:
            e = heapq.heappop(pq2)
            c = p2[e]
            if c > 1:
                jump_cnt = c - 1
                ans = ans + jump_cnt
                nxt_e = e + 1
                if nxt_e not in p2:
                    heapq.heappush(pq2, nxt_e)
                p2[nxt_e] = p2.get(nxt_e, 0) + jump_cnt

    sys.stdout.write(str(ans) + '\n')