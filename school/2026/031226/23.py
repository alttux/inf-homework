import heapq

g = {}
for line in open('23.txt'):
    l, m, w = line.split()
    l, m, w = int(l), int(m), float(w)
    g.setdefault(l, []).append((m, w))

dist = {173: 0}
pq = [(0, 173)]
while pq:
    d, v = heapq.heappop(pq)
    if v == 400:
        print(int(d))
        break
    if d > dist.get(v, float('inf')):
        continue
    for to, w in g.get(v, []):
        if d + w < dist.get(to, float('inf')):
            dist[to] = d + w
            heapq.heappush(pq, (d + w, to))
