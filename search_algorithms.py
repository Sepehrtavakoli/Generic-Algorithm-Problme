
import heapq

from water_concrete import (
    is_goal,
    successors,
    heuristic,
    dead
)


def a_star(start):
    counter = 0

    pq = [(heuristic(start), 0, counter, start)]

    best_g = {start: 0}
    parent = {start: None}
    expanded = 0

    while pq:
        f, g, _, state = heapq.heappop(pq)

        if g > best_g[state]:
            continue

        expanded += 1

        if is_goal(state):
            path = []
            current = state

            while parent[current] is not None:
                previous, action, cost = parent[current]
                path.append((action, cost))
                current = previous

            return path[::-1], g, expanded

        for action, cost, next_state in successors(state):
            if dead(next_state):
                continue

            new_g = g + cost

            if new_g < best_g.get(next_state, float("inf")):
                best_g[next_state] = new_g

                parent[next_state] = (
                    state, action, cost
                )

                counter += 1

                heapq.heappush(
                    pq,
                    (
                        new_g + heuristic(next_state),
                        new_g,
                        counter,
                        next_state
                    )
                )

    return None, None, expanded


def dfs(start):
    stack = [(start, [], 0)]
    visited = {start}
    expanded = 0

    while stack:
        state, path, cost_so_far = stack.pop()
        expanded += 1

        if is_goal(state):
            return path, cost_so_far, expanded

        for action, cost, next_state in successors(state):
            if next_state in visited or dead(next_state):
                continue

            visited.add(next_state)

            stack.append(
                (
                    next_state,
                    path + [(action, cost)],
                    cost_so_far + cost
                )
            )

    return None, None, expanded
