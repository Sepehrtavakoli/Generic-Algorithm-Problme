#Sand Question:

import random
import heapq
from collections import deque

N = 5
P = {0: 0.5, 1: 0.3, 2: 0.2}   


def random_state(n=N, seed=None):
    rnd = random.Random(seed)
    vals, probs = zip(*P.items())
    # state[r] = (ستون۱, ستون۲)  ، r=0 یعنی پایین‌ترین ردیف
    return tuple(tuple(rnd.choices(vals, probs, k=2)) for _ in range(n))


def is_goal(state):
    return all(v == 0 for row in state for v in row)


def successors(state):
    n = len(state)
    res = []
    rows = [list(r) for r in state]

    for c in (0, 1):
        for r in range(n):
            if rows[r][c] == 0:
                continue
            new = [list(x) for x in rows]
            if r == 0:
                i = 0
                while i < n and new[i][c] > 0:
                    new[i][c] = 0
                    i += 1
                res.append((f"باز کردن دریچه ردیف 1 ستون {c+1} (خروج)", new))
            elif rows[r - 1][c] == 0:
                i = r
                while i < n and new[i][c] > 0:
                    new[i - 1][c] = new[i][c]
                    new[i][c] = 0
                    i += 1
                res.append((f"باز کردن دریچه ردیف {r+1} ستون {c+1}", new))

    for r in range(n):
        if sorted(rows[r]) == [0, 2]:
            new = [list(x) for x in rows]
            new[r] = [1, 1]
            res.append((f"دریچه عمودی ردیف {r+1}", new))

    return [(a, tuple(tuple(x) for x in s)) for a, s in res]


# ---------- DFS ----------
def dfs(start):
    stack = [(start, [])]
    visited = {start}
    expanded = 0
    while stack:
        state, path = stack.pop()
        expanded += 1
        if is_goal(state):
            return path, expanded
        for act, nxt in successors(state):
            if nxt not in visited:
                visited.add(nxt)
                stack.append((nxt, path + [act]))
    return None, expanded


# ---------- A* ----------
def heuristic(state):
    h = 0
    n = len(state)
    for c in (0, 1):
        col = [state[r][c] for r in range(n)]
        if any(col):
            h += 1                 # حداقل یک بار خروج
            if col[0] == 0:
                h += 1             # باید اول شن به ردیف ۱ برسد
    return h


def a_star(start):
    pq = [(heuristic(start), 0, start)]
    best_g = {start: 0}
    parent = {start: (None, None)}
    expanded = 0
    while pq:
        f, g, state = heapq.heappop(pq)
        if g > best_g[state]:
            continue
        expanded += 1
        if is_goal(state):
            path = []
            while parent[state][0] is not None:
                state, act = parent[state][0], parent[state][1]
                path.append(act)
            return path[::-1], expanded
        for act, nxt in successors(state):
            ng = g + 1
            if ng < best_g.get(nxt, float("inf")):
                best_g[nxt] = ng
                parent[nxt] = (state, act)
                heapq.heappush(pq, (ng + heuristic(nxt), ng, nxt))
    return None, expanded


def show(state):
    sym = {0: " . ", 1: "0.5", 2: " 1 "}
    n = len(state)
    for r in range(n - 1, -1, -1):
        print(f"ردیف {r+1} | {sym[state[r][0]]} | {sym[state[r][1]]} |")
    print("        ستون1   ستون2")


if __name__ == "__main__":
    start = random_state(N, seed=7)
    print("حالت اولیه:")
    show(start)

    p1, e1 = dfs(start)
    print(f"\nDFS: طول مسیر = {len(p1)} ، گره‌های گسترش‌یافته = {e1}")

    p2, e2 = a_star(start)
    print(f"A* : طول مسیر = {len(p2)} ، گره‌های گسترش‌یافته = {e2}")
    for i, a in enumerate(p2, 1):
        print(f"  {i}. {a}")




#Water & Concrete Question:

import random
import heapq

N = 5               # number of rows (row 1 = bottom)
PEN = 10            # extra cost for every cell that turns into concrete
SIDE_GATE = False   # side gate (cement only: E + C -> H + H), cost 1

# Cell states: E empty | C full cement | H half cement | W water | B concrete (blocked)
PROBS = {"E": 0.5, "C": 0.2, "H": 0.1, "W": 0.2}
CEM = ("C", "H")                       # states that contain cement
KIND = {"C": "c", "H": "c", "W": "w"}  # material type
AMT = {"E": 0, "C": 2, "H": 1, "W": 2, "B": 0}  # amounts in units of 1/2
BY_AMT = {("c", 1): "H", ("c", 2): "C"}


def combine(moving, stay):
    """Result of dropping `moving` onto `stay`; None means illegal move."""
    if stay == "E":
        return moving
    if stay == "B":
        return None                    # concrete is impassable
    if KIND[moving] != KIND[stay]:
        return "B"                     # cement + water -> concrete
    total = AMT[moving] + AMT[stay]
    if KIND[moving] == "c" and total <= 2:
        return BY_AMT[("c", total)]    # H + H = C
    return None                        # overflow (C+H, C+C, W+W, ...)


def random_state(n=N, seed=None):
    """state[r] = (col1, col2); r = 0 is the bottom row."""
    rnd = random.Random(seed)
    vals, ps = zip(*PROBS.items())
    return tuple(tuple(rnd.choices(vals, ps, k=2)) for _ in range(n))


def is_goal(state):
    """Goal: no cell contains cement (water may remain)."""
    return all(x not in CEM for row in state for x in row)


def lowest_B(state, c):
    """Index of the lowest concrete cell in column c (n if none)."""
    for r in range(len(state)):
        if state[r][c] == "B":
            return r
    return len(state)


def dead(state):
    """Cement above a concrete cell can never leave -> unreachable goal."""
    for c in (0, 1):
        lb = lowest_B(state, c)
        if any(state[r][c] in CEM for r in range(lb + 1, len(state))):
            return True
    return False


def successors(state):
    """Return list of (action_name, cost, next_state)."""
    n = len(state)
    res = []

    for c in (0, 1):
        for r in range(n):
            x = state[r][c]
            if x in ("E", "B"):
                continue

            # k = last row of the contiguous non-empty, non-concrete block from r upward
            k = r
            while k + 1 < n and state[k + 1][c] not in ("E", "B"):
                k += 1
            new = [list(row) for row in state]

            if r == 0:
                # Bottom gate: the whole block leaves the shelf, s' = 0
                for i in range(k + 1):
                    new[i][c] = "E"
                cost = 1 + 2 * (AMT[x] + 0)      # = 1 + 4*(s + s'), s in real units
                res.append((f"gate row 1 col {c+1} (exit)", cost, new))
            else:
                merged = combine(x, state[r - 1][c])
                if merged is None:
                    continue
                # Box r drops into row r-1, the block above shifts down by one
                new[r - 1][c] = merged
                for i in range(r, k):
                    new[i][c] = state[i + 1][c]
                new[k][c] = "E"
                # s' = content of the same box after flushing
                s_after = AMT[state[r + 1][c]] if r < k else 0
                cost = 1 + 2 * (AMT[x] + s_after)  # = 1 + 4*(s + s')
                if merged == "B":
                    cost += PEN                    # penalty for creating concrete
                res.append((f"gate row {r+1} col {c+1}", cost, new))

    if SIDE_GATE:
        # Side gate: one cell empty, the other full cement -> both become half cement
        for r in range(n):
            if state[r] in (("E", "C"), ("C", "E")):
                new = [list(row) for row in state]
                new[r] = ["H", "H"]
                res.append((f"side gate row {r+1}", 1, new))

    return [(a, c, tuple(tuple(row) for row in s)) for a, c, s in res]


def heuristic(state):
    """Admissible: every column with cement needs >= 1 exit action (cost >= 3)."""
    h = 0
    for c in (0, 1):
        if any(state[r][c] in CEM for r in range(len(state))):
            h += 3                       # at least one exit action (s >= 1/2 -> cost >= 3)
            if not SIDE_GATE and state[0][c] == "E":
                h += 3                   # cement must first be dropped to row 1 (cost >= 3)
    return h


def a_star(start):
    """Uniform-cost-optimal search guided by an admissible heuristic."""
    cnt = 0                              # tie-breaker for the heap
    pq = [(heuristic(start), 0, cnt, start)]
    best_g = {start: 0}
    parent = {start: None}
    expanded = 0
    while pq:
        f, g, _, state = heapq.heappop(pq)
        if g > best_g[state]:
            continue                     # stale heap entry
        expanded += 1
        if is_goal(state):
            path, s = [], state
            while parent[s] is not None:
                ps, act, c = parent[s]
                path.append((act, c))
                s = ps
            return path[::-1], g, expanded
        for act, c, nxt in successors(state):
            if dead(nxt):
                continue                 # prune dead ends
            ng = g + c
            if ng < best_g.get(nxt, float("inf")):
                best_g[nxt] = ng
                parent[nxt] = (state, act, c)
                cnt += 1
                heapq.heappush(pq, (ng + heuristic(nxt), ng, cnt, nxt))
    return None, None, expanded


def dfs(start):
    """Plain DFS with a visited set: finds a valid plan, not necessarily cheapest."""
    stack = [(start, [], 0)]
    visited = {start}
    expanded = 0
    while stack:
        state, path, g = stack.pop()
        expanded += 1
        if is_goal(state):
            return path, g, expanded
        for act, c, nxt in successors(state):
            if nxt not in visited and not dead(nxt):
                visited.add(nxt)
                stack.append((nxt, path + [(act, c)], g + c))
    return None, None, expanded


def show(state):
    sym = {"E": " . ", "C": " C ", "H": "C/2", "W": " W ", "B": "###"}
    for r in range(len(state) - 1, -1, -1):
        print(f"row {r+1} | {sym[state[r][0]]} | {sym[state[r][1]]} |")
    print("         col1    col2")


if __name__ == "__main__":
    start = random_state(N, seed=3)
    print("Initial state:")
    show(start)

    p1, c1, e1 = dfs(start)
    print(f"\nDFS: cost = {c1}, length = {len(p1) if p1 else None}, expanded = {e1}")

    p2, c2, e2 = a_star(start)
    print(f"A* : cost = {c2}, length = {len(p2) if p2 else None}, expanded = {e2}")
    for i, (a, c) in enumerate(p2 or [], 1):
        print(f"  {i}. {a}   (cost {c})")