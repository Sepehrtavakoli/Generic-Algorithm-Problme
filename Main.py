from water_concrete import random_state, show
from search_algorithms import a_star
from genetic_algorithm import run_genetic_algorithm
from benchmark import run_benchmark


def main():
    print("=" * 55)
    print("WATER AND CONCRETE - GENETIC ALGORITHM PROJECT")
    print("=" * 55)

    initial_state = random_state(seed=3)

    print("\nInitial State:")
    show(initial_state)

    print("\nRunning A*...")

    astar_path, astar_cost, expanded = a_star(initial_state)

    print(f"A* cost: {astar_cost}")
    print(f"A* expanded nodes: {expanded}")

    print("\nRunning Genetic Algorithm...")

    ga_result = run_genetic_algorithm(
        initial_state,
        seed=42
    )

    evaluation = ga_result["evaluation"]

    print(f"Reached goal: {evaluation.reached_goal}")
    print(f"Path cost: {evaluation.path_cost}")
    print(f"Minimum heuristic: {evaluation.min_conflict}")
    print(f"Generations: {ga_result['generations']}")

    print("\nRunning 100-trial benchmark...")

    run_benchmark(num_trials=100)


if __name__ == "__main__":
    run_benchmark(
        num_trials=100,
        pop_size=100,
        chromosome_length=40,
        generations=250
    )