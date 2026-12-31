
import heapq

from water_concrete import is_goal, successors, dead


def uniform_cost_search(start):
    counter = 0

    priority_queue = [(0, counter, start)]

    best_cost = {start: 0}
    parent = {start: None}

    expanded = 0

    while priority_queue:
        cost_so_far, _, state = heapq.heappop(priority_queue)

        if cost_so_far > best_cost[state]:
            continue

        expanded += 1

        if is_goal(state):
            path = []
            current = state

            while parent[current] is not None:
                previous, action, action_cost = parent[current]
                path.append((action, action_cost))
                current = previous

            return path[::-1], cost_so_far, expanded

        for action, action_cost, next_state in successors(state):

            if dead(next_state):
                continue

            new_cost = cost_so_far + action_cost

            if new_cost < best_cost.get(next_state, float("inf")):
                best_cost[next_state] = new_cost

                parent[next_state] = (
                    state,
                    action,
                    action_cost
                )

                counter += 1

                heapq.heappush(
                    priority_queue,
                    (new_cost, counter, next_state)
                )

    return None, None, expanded
