
from collections import defaultdict, deque
from math import isqrt

PNT= {'1': (47,30), '2': (29,59), '3':(56,35)}
NODE = '2026'



def bfs(start, adj_nodes):

    distance = {start: 0}

    q = deque([start])
    while q:
        node = q.popleft()
        for adj in adj_nodes[node]:
            if adj not in distance:
                distance[adj] = distance[node] + 1
                q.append(adj)

    return distance


def part1(adj_node):
    edges = [key for key, val in adj_node.items() if len(val) == 2]
    distances = [bfs(key, adj_node) for key in edges]
    n = isqrt(len(adj_node))

    dist_n = list(filter(lambda k: all(d.get(k) == n-1 for d in distances), adj_node))
    return(dist_n)




def find_pos(pt, dA, dB, n):
    x = (dA[pt] + dB[pt] - n + 1)//2
    y = (dA[pt] - dB[pt] + n - 1)//2

    return x,y


def part2(adj_node):
    edges = [key for key, val in adj_node.items() if len(val) == 2]
    distances = [bfs(key, adj_node) for key in edges]
    n = isqrt(len(adj_node))

    for dA in distances:

        for b, dB in zip(edges, distances):
            if dA[b] != n-1:
                continue
            pos = {pt: find_pos(pt, dA, dB, n) for pt in PNT}
            offset = (PNT["1"][0] - pos["1"][0] , PNT["1"][1] - pos["1"][1])
            
            if all((pos[p][0] + offset[0], pos[p][1] + offset[1]) == PNT[p] for p in pos):
                ans = find_pos(NODE, dA, dB, n)
                return tuple(a + b for a, b in zip(ans, offset))

if __name__ == "__main__":
    adj_node = defaultdict(list)
  
    with open("input.txt", "r") as f:
        for line in f.readlines():
            line = line.strip()
            l, right = line.split("-")

            for r in right.split(","):
                adj_node[l].append(r)
                adj_node[r].append(l)

    print(part1(adj_node))
    print(part2(adj_node))



            






