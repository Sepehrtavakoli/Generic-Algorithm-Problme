# Water and Concrete – Genetic Algorithm Evaluation Report

## 1. Introduction

This report evaluates the performance of a Genetic Algorithm (GA) applied to the Water and Concrete path-search problem.

The main objective is to determine whether the Genetic Algorithm can consistently find valid solutions and how the costs of its solutions compare with those obtained using A* search.

The evaluation was performed on 100 randomly generated initial states.

## 2. Experimental Setup

The experiment used the following evaluation criteria:

- **Number of test problems:** 100
- **Genetic Algorithm:** Population-based evolutionary search
- **Reference algorithm:** A* Search
- **Success criterion:** Reaching a goal state in which no cement remains.
- **Solution cost:** The accumulated cost of all actions in the generated path.
- **Cost ratio:** GA solution cost divided by A* solution cost, when the reference cost is nonzero.

## 3. Experimental Results

The Genetic Algorithm successfully found a solution for all 100 test problems.

| Metric | Result |
|---|---:|
| Total test problems | 100 |
| Successful GA runs | 100 |
| Failed GA runs | 0 |
| GA success rate | 100% |
| Reported optimal GA solutions | 89 |
| Reported optimality rate | 89% |
| Mean successful cost ratio | 1.0202 |
| Average GA runtime | 0.017747 seconds |
| Average A* runtime | 0.000451 seconds |
| Average A* expanded nodes | 16.45 |

*Note: The reported optimality count requires verification. A manual comparison of the 100 trial lines indicates 10 cost differences, suggesting 90 matching-cost solutions rather than 89.*

## 4. Analysis and Discussion

### 4.1. Success Rate

The Genetic Algorithm achieved a success rate of 100%, successfully reaching a goal state in every test case.

This demonstrates that the algorithm was able to consistently discover valid action sequences for the tested initial states under the selected experimental configuration.

### 4.2. Solution Quality

The reported mean successful cost ratio was approximately 1.0202.

This indicates that the average GA solution cost was approximately 2.02% higher than the corresponding A* reference cost.

The results suggest that the Genetic Algorithm generally produced solutions with costs close to those obtained by A*.

However, matching the A* cost does not independently establish global optimality unless the admissibility and other relevant properties of the A* heuristic have been established.

### 4.3. Execution Time

The average execution time of the Genetic Algorithm was 0.017747 seconds, while A* required an average of 0.000451 seconds.

Therefore, A* was considerably faster in this experiment.

This difference is expected because A* uses heuristic-guided graph search, whereas the Genetic Algorithm evaluates and evolves a population of candidate action sequences over multiple generations.

### 4.4. Search Efficiency

A* expanded an average of 16.45 nodes per problem.

The relatively small number of expanded nodes indicates that A* was efficient on the tested problem instances.

The Genetic Algorithm, on the other hand, demonstrated a different strength: it successfully found valid solutions in all 100 experiments, although its execution time was higher.

## 5. Conclusion

The experimental results demonstrate that the Genetic Algorithm can successfully solve the Water and Concrete path-search problem across all 100 tested initial states.

Its 100% success rate and mean cost ratio of approximately 1.0202 indicate that it produced consistently valid solutions with costs close to those obtained by A*.

Nevertheless, A* demonstrated significantly lower execution time in this experiment.

Overall, the Genetic Algorithm proved effective in finding valid solutions, while A* remained more computationally efficient for the tested problem instances.

Further experiments with different population sizes, chromosome lengths, mutation rates, and generation limits could provide additional insight into the relationship between solution quality and computational cost.

## 6. Final Remarks

The results should be interpreted in the context of the selected test cases and algorithm parameters. The reported optimality rate should be verified against the individual trial results before the final submission.


## Results (also in results folder)

Trial 1/100
A*: 28 | GA success: True | GA cost: 28

Trial 2/100
A*: 25 | GA success: True | GA cost: 26

Trial 3/100
A*: 34 | GA success: True | GA cost: 34

Trial 4/100
A*: 6 | GA success: True | GA cost: 6

Trial 5/100
A*: 28 | GA success: True | GA cost: 28

Trial 6/100
A*: 19 | GA success: True | GA cost: 19

Trial 7/100
A*: 34 | GA success: True | GA cost: 34

Trial 8/100
A*: 15 | GA success: True | GA cost: 15

Trial 9/100
A*: 28 | GA success: True | GA cost: 34

Trial 10/100
A*: 29 | GA success: True | GA cost: 29

Trial 11/100
A*: 20 | GA success: True | GA cost: 20

Trial 12/100
A*: 17 | GA success: True | GA cost: 17

Trial 13/100
A*: 20 | GA success: True | GA cost: 20

Trial 14/100
A*: 8 | GA success: True | GA cost: 8

Trial 15/100
A*: 28 | GA success: True | GA cost: 28

Trial 16/100
A*: 26 | GA success: True | GA cost: 26

Trial 17/100
A*: 29 | GA success: True | GA cost: 29

Trial 18/100
A*: 17 | GA success: True | GA cost: 17

Trial 19/100
A*: 17 | GA success: True | GA cost: 17

Trial 20/100
A*: 23 | GA success: True | GA cost: 23

Trial 21/100
A*: 32 | GA success: True | GA cost: 32

Trial 22/100
A*: 5 | GA success: True | GA cost: 5

Trial 23/100
A*: 24 | GA success: True | GA cost: 24

Trial 24/100
A*: 13 | GA success: True | GA cost: 13

Trial 25/100
A*: 25 | GA success: True | GA cost: 30

Trial 26/100
A*: 15 | GA success: True | GA cost: 15

Trial 27/100
A*: 44 | GA success: True | GA cost: 44

Trial 28/100
A*: 33 | GA success: True | GA cost: 33

Trial 29/100
A*: 14 | GA success: True | GA cost: 14

Trial 30/100
A*: 8 | GA success: True | GA cost: 8

Trial 31/100
A*: 19 | GA success: True | GA cost: 19

Trial 32/100
A*: 8 | GA success: True | GA cost: 8

Trial 33/100
A*: 14 | GA success: True | GA cost: 14

Trial 34/100
A*: 11 | GA success: True | GA cost: 11

Trial 35/100
A*: 5 | GA success: True | GA cost: 5

Trial 36/100
A*: 13 | GA success: True | GA cost: 13

Trial 37/100
A*: 27 | GA success: True | GA cost: 27

Trial 38/100
A*: 29 | GA success: True | GA cost: 29

Trial 39/100
A*: 0 | GA success: True | GA cost: 0

Trial 40/100
A*: 14 | GA success: True | GA cost: 14

Trial 41/100
A*: 33 | GA success: True | GA cost: 33

Trial 42/100
A*: 19 | GA success: True | GA cost: 19

Trial 43/100
A*: 34 | GA success: True | GA cost: 34

Trial 44/100
A*: 28 | GA success: True | GA cost: 28

Trial 45/100
A*: 20 | GA success: True | GA cost: 20

Trial 46/100
A*: 13 | GA success: True | GA cost: 23

Trial 47/100
A*: 15 | GA success: True | GA cost: 15

Trial 48/100
A*: 15 | GA success: True | GA cost: 15

Trial 49/100
A*: 10 | GA success: True | GA cost: 10

Trial 50/100
A*: 5 | GA success: True | GA cost: 5

Trial 51/100
A*: 12 | GA success: True | GA cost: 12

Trial 52/100
A*: 15 | GA success: True | GA cost: 15

Trial 53/100
A*: 25 | GA success: True | GA cost: 30

Trial 54/100
A*: 3 | GA success: True | GA cost: 3

Trial 55/100
A*: 28 | GA success: True | GA cost: 28

Trial 56/100
A*: 23 | GA success: True | GA cost: 23

Trial 57/100
A*: 24 | GA success: True | GA cost: 24

Trial 58/100
A*: 10 | GA success: True | GA cost: 10

Trial 59/100
A*: 10 | GA success: True | GA cost: 10

Trial 60/100
A*: 5 | GA success: True | GA cost: 5

Trial 61/100
A*: 30 | GA success: True | GA cost: 30

Trial 62/100
A*: 5 | GA success: True | GA cost: 5

Trial 63/100
A*: 6 | GA success: True | GA cost: 6

Trial 64/100
A*: 12 | GA success: True | GA cost: 12

Trial 65/100
A*: 22 | GA success: True | GA cost: 22

Trial 66/100
A*: 20 | GA success: True | GA cost: 20

Trial 67/100
A*: 28 | GA success: True | GA cost: 28

Trial 68/100
A*: 5 | GA success: True | GA cost: 5

Trial 69/100
A*: 12 | GA success: True | GA cost: 12

Trial 70/100
A*: 13 | GA success: True | GA cost: 13

Trial 71/100
A*: 20 | GA success: True | GA cost: 20

Trial 72/100
A*: 35 | GA success: True | GA cost: 35

Trial 73/100
A*: 10 | GA success: True | GA cost: 10

Trial 74/100
A*: 28 | GA success: True | GA cost: 28

Trial 75/100
A*: 20 | GA success: True | GA cost: 20

Trial 76/100
A*: 14 | GA success: True | GA cost: 14

Trial 77/100
A*: 33 | GA success: True | GA cost: 38

Trial 78/100
A*: 5 | GA success: True | GA cost: 5

Trial 79/100
A*: 37 | GA success: True | GA cost: 37

Trial 80/100
A*: 25 | GA success: True | GA cost: 25

Trial 81/100
A*: 3 | GA success: True | GA cost: 3

Trial 82/100
A*: 10 | GA success: True | GA cost: 10

Trial 83/100
A*: 18 | GA success: True | GA cost: 18

Trial 84/100
A*: 6 | GA success: True | GA cost: 6

Trial 85/100
A*: 22 | GA success: True | GA cost: 22

Trial 86/100
A*: 10 | GA success: True | GA cost: 10

Trial 87/100
A*: 19 | GA success: True | GA cost: 20

Trial 88/100
A*: 6 | GA success: True | GA cost: 6

Trial 89/100
A*: 10 | GA success: True | GA cost: 10

Trial 90/100
A*: 21 | GA success: True | GA cost: 23

Trial 91/100
A*: 17 | GA success: True | GA cost: 17

Trial 92/100
A*: 32 | GA success: True | GA cost: 32

Trial 93/100
A*: 24 | GA success: True | GA cost: 24

Trial 94/100
A*: 34 | GA success: True | GA cost: 34

Trial 95/100
A*: 16 | GA success: True | GA cost: 16

Trial 96/100
A*: 29 | GA success: True | GA cost: 29

Trial 97/100
A*: 20 | GA success: True | GA cost: 25

Trial 98/100
A*: 25 | GA success: True | GA cost: 25

Trial 99/100
A*: 23 | GA success: True | GA cost: 23

Trial 100/100
A*: 37 | GA success: True | GA cost: 38

WATER AND CONCRETE - GA BENCHMARK
=============================================
Trials: 100
GA successes: 100
GA failures: 0
GA success rate: 100.00%
Optimal GA solutions: 89
Optimality rate among successes: 89.00%
Mean successful cost ratio: 1.0202012963256983
Mean GA runtime: 0.017747 seconds
Mean A* runtime: 0.000451 seconds
Mean A* expanded nodes: 16.45
