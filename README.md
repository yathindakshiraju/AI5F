# AI5F

**Artificial Intelligence Laboratory Programs – BMS College of Engineering**

| | |
|---|---|
| **Name** | Yathin Dakshiraju |
| **USN** | 1BF24CS336 |
| **College** | BMS College of Engineering, Bengaluru (Autonomous Institution under VTU) |
| **Department** | Computer Science and Engineering |
| **Subject** | Artificial Intelligence |
| **Course Code** | 23CS5PCAIN |
| **Session** | Sep 2026 – Dec 2026 |

This repository contains the Python programs I wrote for the Artificial Intelligence laboratory. They cover game playing, uninformed and informed search, local search, propositional logic and first-order logic. Every program is taken from my lab record, and each output is the screenshot from that record unless it is marked otherwise. The handwritten algorithm pages from my observation book are included as well.

## Experiments

| No. | Experiment | Description | Program | Output |
|:---:|---|---|---|---|
| 1 | Tic-Tac-Toe Game | Human (X) against a rule-based AI (O). The AI wins if it can, otherwise blocks the player's win, then takes the centre, then a corner, then any free cell. | [program01_tic_tac_toe.py](program01_tic_tac_toe.py) | [Output](outputs/README.md#program-1--tic-tac-toe-game) |
| 2 | 8-Puzzle Using Iterative Deepening DFS (IDDFS) | Depth-limited DFS that is repeated with limits 0, 1, 2 … up to a maximum depth. The program in the record searches a graph entered by the user ([see note](#discrepancies-in-the-original-lab-record)). | [program02_iterative_deepening_dfs.py](program02_iterative_deepening_dfs.py) | [Output](outputs/README.md#program-2--8-puzzle-using-iterative-deepening-dfs-iddfs) |
| 3 | A* Search for the 8-Puzzle | A* on the 8-puzzle with `f(n) = g(n) + h(n)`, where `h` is the Manhattan distance. It checks solvability and prints the solution path. | [program03_a_star_8_puzzle.py](program03_a_star_8_puzzle.py) | [Output](outputs/README.md#program-3--a-search-for-the-8-puzzle) |
| 4 | Hill Climbing for 8-Queens | Steepest-ascent hill climbing with random restarts. The heuristic is the number of attacking queen pairs. | [program04_hill_climbing_8_queens.py](program04_hill_climbing_8_queens.py) | [Output](outputs/README.md#program-4--hill-climbing-for-8-queens) |
| 5 | Simulated Annealing for 8-Queens | Simulated annealing with geometric cooling. Worse moves are accepted with probability `e^(-Δ/T)`. The program in the record minimises `f(x) = x²` ([see note](#discrepancies-in-the-original-lab-record)). | [program05_simulated_annealing.py](program05_simulated_annealing.py) | [Output](outputs/README.md#program-5--simulated-annealing-for-8-queens) |
| 6 | Propositional Logic Entailment | Truth-table enumeration for KB = (Q → P) ∧ (P → ¬Q) ∧ (Q ∨ R), checking whether the KB entails R, R → P and Q → R. | [program06_propositional_logic_entailment.py](program06_propositional_logic_entailment.py) | [Output](outputs/README.md#program-6--propositional-logic-entailment) |
| 7 | First-Order Logic Unification | Most general unifier with an occurs check. It unifies `P(a, S)` with `P(R, x)`. | [program07_fol_unification.py](program07_fol_unification.py) | [Output](outputs/README.md#program-7--first-order-logic-unification) |
| 8 | First-Order Logic Forward Chaining | Forward chaining over the American / Missile / Enemy knowledge base to prove `Criminal(Robert)`. | [program08_fol_forward_chaining.py](program08_fol_forward_chaining.py) | [Output (reproduced)](outputs/README.md#program-8--first-order-logic-forward-chaining) |
| 9 | First-Order Logic Resolution | Proof by refutation on a knowledge base in CNF, deriving the empty clause to prove "John likes peanuts". | [program09_fol_resolution.py](program09_fol_resolution.py) | [Output](outputs/README.md#program-9--first-order-logic-resolution) |
| 10 | Alpha-Beta Pruning | Minimax with alpha-beta cut-offs on a depth-3 game tree written as nested lists. | [program10_alpha_beta_pruning.py](program10_alpha_beta_pruning.py) | [Output](outputs/README.md#program-10--alpha-beta-pruning) |
| 11 | First-Order Logic to Conjunctive Normal Form (CNF) | Parses an FOL sentence with NLTK and converts it to Skolemized CNF. | [program11_fol_to_cnf.py](program11_fol_to_cnf.py) | [Output](outputs/README.md#program-11--first-order-logic-to-conjunctive-normal-form-cnf) |

### Additional programs from the lab record

| No. | Experiment | Program | Output |
|:---:|---|---|---|
| 1 (b) | Simple Reflex Vacuum Cleaner Agent - two rooms | [program01b_vacuum_cleaner_two_rooms.py](program01b_vacuum_cleaner_two_rooms.py) | [Output](outputs/README.md#program-1-b--vacuum-cleaner-agent-two-rooms) |
| 1 (c) | Simple Reflex Vacuum Cleaner Agent - four rooms | [program01c_vacuum_cleaner_four_rooms.py](program01c_vacuum_cleaner_four_rooms.py) | [Output](outputs/README.md#program-1-c--vacuum-cleaner-agent-four-rooms) |
| 2 (a) | 8-Puzzle Using Depth-First Search (DFS), a section of the record | No DFS code exists in the record. The code printed in this section is the 8-puzzle A* program, now [program03_a_star_8_puzzle.py](program03_a_star_8_puzzle.py) ([see note](#discrepancies-in-the-original-lab-record)). | [Output](outputs/README.md#program-3--a-search-for-the-8-puzzle) |
| 3 (b) | A* Search on a weighted graph (also printed under Program 3 in the record) | [program03b_a_star_graph.py](program03b_a_star_graph.py) | [Output](outputs/README.md#program-3-b--a-search-on-a-weighted-graph) |

## How to run

Requirements:

- Python 3.8 or newer. I tested with Python 3.14.6 on Windows 11.
- `nltk`, needed only for Program 11. I tested with nltk 3.10.0.

```bash
pip install nltk
```

Run any program from the repository folder:

```bash
python program01_tic_tac_toe.py
```

Programs 1, 2, 3, 3 (b), 5 and 11 read input from the keyboard. These are the inputs used in the lab record:

| Program | Input used in the record |
|---|---|
| 1 | Positions `1`, `7`, `6`, `9`, `2` |
| 2 | 4 nodes: `A → B C`, `B → D`, `C → D`, `D →` (none); start `A`, goal `D`, maximum depth `3` |
| 3 | Start `1 2 3 4 0 6 7 5 8`, goal `1 2 3 4 5 6 7 8 0` |
| 3 (b) | Heuristics `B=4, A=3, C=2, D=6, G=0, S=5`; edges `B A 2`, `B D 5`, `C D 3`, `D G 2`, `S G 10`, `S A 1`, `A C 1`, `C G 4`; start `S`, goal `G` |
| 5 | Initial value `10`, temperature `100`, cooling rate `0.9` |
| 11 | `all x.(Person(x) -> exists y.(Heart(y) & Has(x,y)))` |

Program 9 prints the `□` (empty clause) symbol. On Windows, if you redirect its output to a file, run `python -X utf8 program09_fol_resolution.py` so that the symbol can be encoded.

## Regression test

On 2026-12-08, every program was run with Python 3.14.6 on Windows 11, using the inputs listed above. Each program's result lines were compared automatically with the lines transcribed from the lab record's screenshots.

| Program | Runs | Output matches the record | Corrections to the record's code | Dependencies |
|---|:---:|---|---|---|
| 1 Tic-Tac-Toe | ✅ | ✅ Identical | None | - |
| 1 (b) Vacuum, two rooms | ✅ | ✅ Identical | `[cite: N]` markers removed from comments | - |
| 1 (c) Vacuum, four rooms | ✅ | ✅ Identical | `[cite: N]` markers removed from comments | - |
| 2 IDDFS | ✅ | ✅ Identical | None | - |
| 3 A* 8-Puzzle | ✅ | ✅ Identical | None (moved from the DFS section, see notes) | - |
| 3 (b) A* graph | ✅ | ✅ Identical | None | - |
| 4 Hill Climbing | ✅ | ✅ `Heuristic: 0`. The board differs from run to run because the start board is random. | None | - |
| 5 Simulated Annealing | ✅ | ✅ `Best solution: 0`. The program is random, but the same function reached 0 in 2000 out of 2000 repeated runs. | None | - |
| 6 Entailment | ✅ | ✅ Identical | None | - |
| 7 Unification | ✅ | ✅ Identical | None | - |
| 8 Forward Chaining | ✅ | No valid screenshot in the record. The output shown is a reproduced execution. | None | - |
| 9 Resolution | ✅ | ✅ Identical | `□` restored (it is drawn as a shape in the document) | - |
| 10 Alpha-Beta | ✅ | ✅ Identical | None | - |
| 11 FOL to CNF | ✅ | ✅ Identical | None | `nltk` |

**Result:** 14 of 14 programs ran without errors. 13 match their screenshots in the record, and Program 8 has no valid record screenshot to compare against. None of the programs needed a fix in order to run.

## Discrepancies in the original lab record

I compared the record page by page with this repository. These problems are in the record itself, not in how it was copied. Where the record contains the correct material, the repository uses it. Where it does not, the record's content is kept as it is and the problem is noted here, rather than writing a new program.

1. **Program 8 output screenshot.** The screenshot under Program 8 in the record shows `Optimal value: 5`, which is Program 10's output. It is not used. The image under Program 8 was produced by running the program, and it is labelled inside the image as reproduced.
2. **Program 3 and the "8-Puzzle Using DFS" section.** The record's only 8-puzzle A* program, which uses the Manhattan-distance heuristic, is printed under the DFS section, together with its output screenshot. That program is exactly the algorithm on Program 3's observation page ("A* Manhattan Algorithm"), so it is used here as Program 3. The record contains no DFS program. Its DFS observation page reports 30 moves, which this program does not produce. The graph A* program printed under Program 3 is kept as Program 3 (b).
3. **Program 2 (IDDFS).** The record's code and screenshot run IDDFS on a graph that the user enters. The observation page describes IDDFS on the 8-puzzle, but the record contains no 8-puzzle IDDFS code anywhere, so the record's program is kept.
4. **Program 5 (Simulated Annealing).** The title and the observation page describe 8-Queens, but the record's code and screenshot minimise `f(x) = x²`. The record contains no 8-Queens annealing code. The only 8-Queens code in the record is Program 4. The record's program is kept.
5. **Observation page under Program 11.** It is a second page for FOL Resolution, so it is stored as [observation-book/program09_resolution_2.jpg](observation-book/program09_resolution_2.jpg). The record has no observation page for CNF.

**How the code was copied.** The code was extracted from the record. Every line was checked automatically against the record's text, and nothing in any algorithm was changed:

- Indentation was lost in the document layout, so it was rebuilt from the program structure. In Program 8, the three rule blocks are placed inside the `while` loop. This nesting does not change the output.
- Blank lines left where comments had been lost were removed.
- A two-line header comment was added to each file.

## Repository structure

```
AI5F/
├── README.md
├── program01_tic_tac_toe.py
├── program01b_vacuum_cleaner_two_rooms.py
├── program01c_vacuum_cleaner_four_rooms.py
├── program02_iterative_deepening_dfs.py
├── program03_a_star_8_puzzle.py
├── program03b_a_star_graph.py
├── program04_hill_climbing_8_queens.py
├── program05_simulated_annealing.py
├── program06_propositional_logic_entailment.py
├── program07_fol_unification.py
├── program08_fol_forward_chaining.py
├── program09_fol_resolution.py
├── program10_alpha_beta_pruning.py
├── program11_fol_to_cnf.py
├── outputs/            # 15 screenshots from the record, 1 reproduced output (Program 8), transcriptions in outputs/README.md
└── observation-book/   # Handwritten algorithm pages from the observation book
```
