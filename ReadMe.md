
# Water and Concrete - Genetic Algorithm

## Project Description

This project implements a Genetic Algorithm (GA) to solve the
Water and Concrete path-search problem.

The Genetic Algorithm is compared with A* search over 100
randomly generated initial states.

## Requirements

- Python 3.9 or newer
- No external Python packages required

## Project Structure

```text
Water_Concrete_GA/
├── main.py
├── water_concrete.py
├── genetic_algorithm.py
├── search_algorithms.py
├── benchmark.py
├── requirements.txt
├── README.md
└── results/
```

## Installation

Clone or download the project.

Open a terminal in the project directory.

No external dependencies need to be installed.

## Execution

Run:

```bash
python main.py
```

The program runs A*, the Genetic Algorithm, and the
100-trial benchmark.

## Genetic Algorithm Configuration

| Parameter | Value |
|---|---:|
| Population size | 100 |
| Chromosome length | 40 |
| Maximum generations | 250 |
| Elitism | 2 |
| Mutation probability | 0.15 |
| Crossover | Two-point |
| Selection | Roulette wheel |

## Evaluation

Successful chromosomes receive a high fitness score based
on their path cost.

Unsuccessful chromosomes receive a fitness score based
on their minimum heuristic value.

Invalid chromosomes receive zero fitness.

## Benchmark Metrics

The benchmark records:

- GA success count
- GA success rate
- Optimality rate among successful GA runs
- Mean GA/A* path-cost ratio among successful runs
- Average execution time
- Average A* expanded nodes

## Output

The benchmark creates:

- `results/benchmark_results.csv`
- `results/benchmark_report.txt`

## Important Note

A failed GA run does not produce a valid solution path.
Its path-cost ratio is therefore undefined.
The successful-only ratio is reported separately.
