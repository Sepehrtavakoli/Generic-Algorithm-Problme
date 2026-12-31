
import csv
import os
import time

from water_concrete import random_state
from genetic_algorithm import run_genetic_algorithm
from search_algorithms import a_star


def run_benchmark(
    num_trials=100,
    pop_size=100,
    chromosome_length=40,
    generations=250
):
    os.makedirs("results", exist_ok=True)

    results = []

    ga_successes = 0
    optimal_successes = 0
    successful_ratios = []

    ga_times = []
    astar_times = []
    astar_expanded = []

    for trial in range(num_trials):
        seed = 1000 + trial
        start = random_state(seed=seed)

        print(f"\nTrial {trial + 1}/{num_trials}")

        start_time = time.perf_counter()
        optimal_path, optimal_cost, expanded = a_star(start)
        astar_time = time.perf_counter() - start_time

        start_time = time.perf_counter()

        ga_result = run_genetic_algorithm(
            start,
            seed=seed + 5000,
            pop_size=pop_size,
            chromosome_length=chromosome_length,
            generations=generations
        )

        ga_time = time.perf_counter() - start_time

        evaluation = ga_result["evaluation"]
        success = evaluation.reached_goal

        ratio = None
        optimal_match = False

        if success:
            ga_successes += 1

            if optimal_cost is not None and optimal_cost > 0:
                ratio = evaluation.path_cost / optimal_cost
                successful_ratios.append(ratio)

                if evaluation.path_cost == optimal_cost:
                    optimal_successes += 1
                    optimal_match = True

        results.append({
            "trial": trial + 1,
            "seed": seed,
            "astar_cost": optimal_cost,
            "astar_expanded": expanded,
            "astar_time": astar_time,
            "ga_success": success,
            "ga_cost": evaluation.path_cost,
            "ga_min_conflict": evaluation.min_conflict,
            "ga_generations": ga_result["generations"],
            "ga_time": ga_time,
            "cost_ratio": ratio,
            "optimal_match": optimal_match
        })

        ga_times.append(ga_time)
        astar_times.append(astar_time)
        astar_expanded.append(expanded)

        print(
            f"A*: {optimal_cost} | "
            f"GA success: {success} | "
            f"GA cost: {evaluation.path_cost}"
        )

    csv_path = "results/benchmark_results.csv"

    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    success_rate = ga_successes / num_trials * 100

    optimality_rate = (
        optimal_successes / ga_successes * 100
        if ga_successes else 0
    )

    mean_ratio = (
        sum(successful_ratios) / len(successful_ratios)
        if successful_ratios else None
    )

    report = [
        "WATER AND CONCRETE - GA BENCHMARK",
        "=" * 45,
        f"Trials: {num_trials}",
        f"GA successes: {ga_successes}",
        f"GA failures: {num_trials - ga_successes}",
        f"GA success rate: {success_rate:.2f}%",
        f"Optimal GA solutions: {optimal_successes}",
        f"Optimality rate among successes: {optimality_rate:.2f}%",
        f"Mean successful cost ratio: {mean_ratio}",
        f"Mean GA runtime: {sum(ga_times) / num_trials:.6f} seconds",
        f"Mean A* runtime: {sum(astar_times) / num_trials:.6f} seconds",
        f"Mean A* expanded nodes: {sum(astar_expanded) / num_trials:.2f}",
        "",
        "Failed GA runs have no valid solution cost ratio.",
        "Therefore, the all-trial mean ratio is undefined if failures exist."
    ]

    report_text = "\n".join(report)

    with open(
        "results/benchmark_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(report_text)

    print("\n" + report_text)

    return results
