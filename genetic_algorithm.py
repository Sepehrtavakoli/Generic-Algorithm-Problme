
import random
from dataclasses import dataclass

from water_concrete import (
    is_goal,
    successors,
    heuristic,
    dead
)


POP_SIZE = 100
CHROMOSOME_LENGTH = 40
GENERATIONS = 250
ELITE_SIZE = 2
MUTATION_RATE = 0.15
GOAL_BASE_SCORE = 1_000_000

NOOP = "NOOP"


@dataclass
class Evaluation:
    reached_goal: bool
    path_cost: float
    min_conflict: int
    fitness: float
    actions_used: int


def evaluate_chromosome(start, chromosome):
    state = start
    total_cost = 0
    min_conflict = heuristic(state)
    actions_used = 0

    for action in chromosome:
        if is_goal(state):
            break

        available = {
            name: (cost, nxt)
            for name, cost, nxt in successors(state)
        }

        if action == NOOP:
            continue

        if action not in available:
            return Evaluation(
                False, total_cost, min_conflict, 0.0, actions_used
            )

        cost, next_state = available[action]

        state = next_state
        total_cost += cost
        actions_used += 1

        min_conflict = min(min_conflict, heuristic(state))

        if dead(state):
            break

    reached = is_goal(state)

    if reached:
        fitness = GOAL_BASE_SCORE - total_cost
    else:
        fitness = 1.0 / (1.0 + min_conflict)

    return Evaluation(
        reached,
        total_cost,
        min_conflict,
        fitness,
        actions_used
    )


def create_random_chromosome(start, rng):
    chromosome = []
    state = start

    for _ in range(CHROMOSOME_LENGTH):
        if is_goal(state):
            chromosome.append(NOOP)
            continue

        available = successors(state)

        if not available or dead(state):
            chromosome.append(NOOP)
            continue

        action, _, next_state = rng.choice(available)
        chromosome.append(action)
        state = next_state

    return chromosome


def create_initial_population(start, rng):
    return [
        create_random_chromosome(start, rng)
        for _ in range(POP_SIZE)
    ]


def roulette_selection(population, evaluations, rng):
    weights = [
        max(0.0, result.fitness)
        for result in evaluations
    ]

    if sum(weights) == 0:
        return [
            rng.choice(population)[:]
            for _ in range(POP_SIZE)
        ]

    selected = rng.choices(
        population,
        weights=weights,
        k=POP_SIZE
    )

    return [individual[:] for individual in selected]


def crossover(parent1, parent2, rng):
    length = len(parent1)

    if length < 3:
        return parent1[:], parent2[:]

    p1, p2 = sorted(rng.sample(range(1, length), 2))

    child1 = (
        parent1[:p1]
        + parent2[p1:p2]
        + parent1[p2:]
    )

    child2 = (
        parent2[:p1]
        + parent1[p1:p2]
        + parent2[p2:]
    )

    return child1, child2


def mutate(chromosome, start, rng):
    chromosome = chromosome[:]

    if rng.random() >= MUTATION_RATE:
        return chromosome

    mutation_type = rng.choice(
        ["replace", "swap", "reverse"]
    )

    length = len(chromosome)

    if mutation_type == "replace":
        position = rng.randrange(length)
        state = start
        valid_actions = []

        for i in range(position):
            available = {
                name: nxt
                for name, _, nxt in successors(state)
            }

            if chromosome[i] == NOOP:
                break

            if chromosome[i] not in available:
                break

            state = available[chromosome[i]]

        else:
            if not is_goal(state):
                valid_actions = [
                    action
                    for action, _, _ in successors(state)
                ]

        if valid_actions:
            chromosome[position] = rng.choice(valid_actions)

    elif mutation_type == "swap":
        i, j = rng.sample(range(length), 2)
        chromosome[i], chromosome[j] = (
            chromosome[j], chromosome[i]
        )

    elif mutation_type == "reverse":
        i, j = sorted(rng.sample(range(length), 2))
        chromosome[i:j + 1] = reversed(
            chromosome[i:j + 1]
        )

    return chromosome


def run_genetic_algorithm(
    start,
    seed=None,
    pop_size=POP_SIZE,
    chromosome_length=CHROMOSOME_LENGTH,
    generations=GENERATIONS
):
    global CHROMOSOME_LENGTH

    old_length = CHROMOSOME_LENGTH
    CHROMOSOME_LENGTH = chromosome_length

    try:
        rng = random.Random(seed)
        population = create_initial_population(start, rng)

        best_chromosome = None
        best_evaluation = None
        generations_used = 0

        for generation in range(generations):
            evaluations = [
                evaluate_chromosome(start, chromosome)
                for chromosome in population
            ]

            ranked = sorted(
                zip(population, evaluations),
                key=lambda item: item[1].fitness,
                reverse=True
            )

            current_chromosome = ranked[0][0]
            current_evaluation = ranked[0][1]

            if (
                best_evaluation is None
                or current_evaluation.fitness > best_evaluation.fitness
            ):
                best_chromosome = current_chromosome[:]
                best_evaluation = current_evaluation

            generations_used = generation + 1

            if best_evaluation.reached_goal:
                break

            new_population = [
                chromosome[:]
                for chromosome, _ in ranked[:ELITE_SIZE]
            ]

            mating_pool = roulette_selection(
                population, evaluations, rng
            )

            while len(new_population) < pop_size:
                parent1 = rng.choice(mating_pool)
                parent2 = rng.choice(mating_pool)

                child1, child2 = crossover(
                    parent1, parent2, rng
                )

                child1 = mutate(child1, start, rng)
                child2 = mutate(child2, start, rng)

                new_population.append(child1)

                if len(new_population) < pop_size:
                    new_population.append(child2)

            population = new_population

        return {
            "chromosome": best_chromosome,
            "evaluation": best_evaluation,
            "generations": generations_used
        }

    finally:
        CHROMOSOME_LENGTH = old_length
