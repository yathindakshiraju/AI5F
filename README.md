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
| **Session** | Sep 2026 - Dec 2026 |

This repository contains the Python programs I wrote for the Artificial Intelligence laboratory. It covers game playing, uninformed and informed search, local search, propositional logic and first-order logic. Every program is taken from my lab record. The outputs come from the screenshots in that record, and the handwritten algorithm pages from my observation book are included as well.

## Experiments

| No. | Experiment | Description | Program | Output |
|:---:|---|---|---|---|
| 1 | Tic-Tac-Toe Game | Human (X) against a rule-based AI (O). The AI wins if it can, otherwise blocks the player's win, then takes the centre, then a corner, then any free cell. | [program01_tic_tac_toe.py](program01_tic_tac_toe.py) | [Output](outputs/README.md#program-1--tic-tac-toe-game) |
| 2 | 8-Puzzle Using Iterative Deepening DFS (IDDFS) | Depth-limited DFS that is repeated with limits 0, 1, 2 … up to a maximum depth, on a graph entered by the user. | [program02_iterative_deepening_dfs.py](program02_iterative_deepening_dfs.py) | [Output](outputs/README.md#program-2--8-puzzle-using-iterative-deepening-dfs-iddfs) |
| 3 | A* Search for the 8-Puzzle | A* search with `f(n) = g(n) + h(n)` on a weighted undirected graph and a heuristic table entered by the user. | [program03_a_star_search.py](program03_a_star_search.py) | [Output](outputs/README.md#program-3--a-search-for-the-8-puzzle) |
| 4 | Hill Climbing for 8-Queens | Steepest-ascent hill climbing with random restarts. The heuristic is the number of attacking queen pairs. | [program04_hill_climbing_8_queens.py](program04_hill_climbing_8_queens.py) | [Output](outputs/README.md#program-4--hill-climbing-for-8-queens) |
| 5 | Simulated Annealing for 8-Queens | Simulated annealing that minimises `f(x) = x²`. Worse moves are accepted with probability `e^(-Δ/T)` and the temperature cools geometrically. | [program05_simulated_annealing.py](program05_simulated_annealing.py) | [Output](outputs/README.md#program-5--simulated-annealing-for-8-queens) |
| 6 | Propositional Logic Entailment | Truth-table enumeration for KB = (Q → P) ∧ (P → ¬Q) ∧ (Q ∨ R), checking whether the KB entails R, R → P and Q → R. | [program06_propositional_logic_entailment.py](program06_propositional_logic_entailment.py) | [Output](outputs/README.md#program-6--propositional-logic-entailment) |
| 7 | First-Order Logic Unification | Most general unifier with an occurs check. It unifies `P(a, S)` with `P(R, x)`. | [program07_fol_unification.py](program07_fol_unification.py) | [Output](outputs/README.md#program-7--first-order-logic-unification) |
| 8 | First-Order Logic Forward Chaining | Forward chaining over the American / Missile / Enemy knowledge base to prove `Criminal(Robert)`. | [program08_fol_forward_chaining.py](program08_fol_forward_chaining.py) | [Output](outputs/README.md#program-8--first-order-logic-forward-chaining) |
| 9 | First-Order Logic Resolution | Proof by refutation on a knowledge base in CNF, deriving the empty clause to prove "John likes peanuts". | [program09_fol_resolution.py](program09_fol_resolution.py) | [Output](outputs/README.md#program-9--first-order-logic-resolution) |
| 10 | Alpha-Beta Pruning | Minimax with alpha-beta cut-offs on a depth-3 game tree written as nested lists. | [program10_alpha_beta_pruning.py](program10_alpha_beta_pruning.py) | [Output](outputs/README.md#program-10--alpha-beta-pruning) |
| 11 | First-Order Logic to Conjunctive Normal Form (CNF) | Parses an FOL sentence with NLTK and converts it to Skolemized CNF. | [program11_fol_to_cnf.py](program11_fol_to_cnf.py) | [Output](outputs/README.md#program-11--first-order-logic-to-conjunctive-normal-form-cnf) |

### Additional programs from the lab record

The lab record lists these under Programs 1 and 2, so they are included as well:

| No. | Experiment | Program | Output |
|:---:|---|---|---|
| 1 (b) | Simple Reflex Vacuum Cleaner Agent - two rooms | [program01b_vacuum_cleaner_two_rooms.py](program01b_vacuum_cleaner_two_rooms.py) | [Output](outputs/README.md#program-1-b--vacuum-cleaner-agent-two-rooms) |
| 1 (c) | Simple Reflex Vacuum Cleaner Agent - four rooms | [program01c_vacuum_cleaner_four_rooms.py](program01c_vacuum_cleaner_four_rooms.py) | [Output](outputs/README.md#program-1-c--vacuum-cleaner-agent-four-rooms) |
| 2 (a) | 8-Puzzle (record section titled "Using Depth-First Search (DFS)") | [program02a_8_puzzle.py](program02a_8_puzzle.py) | [Output](outputs/README.md#program-2-a--8-puzzle) |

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

Programs 1, 2, 2 (a), 3, 5 and 11 read input from the keyboard. These are the inputs used in the lab record:

| Program | Input used in the record |
|---|---|
| 1 | Positions `1`, `7`, `6`, `9`, `2` |
| 2 (a) | Start `1 2 3 4 0 6 7 5 8`, goal `1 2 3 4 5 6 7 8 0` |
| 2 | 4 nodes: `A → B C`, `B → D`, `C → D`, `D →` (none); start `A`, goal `D`, maximum depth `3` |
| 3 | Heuristics `B=4, A=3, C=2, D=6, G=0, S=5`; edges `B A 2`, `B D 5`, `C D 3`, `D G 2`, `S G 10`, `S A 1`, `A C 1`, `C G 4`; start `S`, goal `G` |
| 5 | Initial value `10`, temperature `100`, cooling rate `0.9` |
| 11 | `all x.(Person(x) -> exists y.(Heart(y) & Has(x,y)))` |

Program 9 prints the `□` (empty clause) symbol. On Windows, if you redirect its output to a file, run `python -X utf8 program09_fol_resolution.py` so that the symbol can be encoded.

## Verification

On 2026-12-08, all 14 programs were run with Python 3.14.6, using the inputs listed above. Each program's result lines were compared automatically with the lines transcribed from the lab record's screenshots.

| Program | Ran | Result compared with the lab record |
|---|:---:|---|
| 1, 1 (b), 1 (c), 2 (a), 2, 3, 6, 7, 9, 10, 11 | ✅ | Identical to the record |
| 4 Hill Climbing | ✅ | Valid solution with `Heuristic: 0`. The board differs from run to run because the start board is random. |
| 5 Simulated Annealing | ✅ | `Best solution: 0`, `Minimum value: 0`, as in the record. The program is random, but the same function reached 0 in 2000 out of 2000 repeated runs. |
| 8 Forward Chaining | ✅ | `Query proved: Robert is a criminal.` The record has no usable screenshot for this program (see the notes below). |

## Notes on the lab record

These points are recorded so that the repository is an exact and honest copy of the lab record:

1. **Program 8 output.** The screenshot under Program 8 in the record shows `Optimal value: 5`, which is the output of Program 10 (Alpha-Beta Pruning). It was not used. The Program 8 output in [outputs/README.md](outputs/README.md) was generated by running the program and is labelled that way.
2. **Titles compared with code.** Each program is kept exactly as written in the record, under the record's title:
   - Programs 2 and 3 search a graph that the user enters, even though their titles mention the 8-puzzle.
   - Program 5 minimises `f(x) = x²`, even though its title mentions 8-Queens. The observation book page describes simulated annealing for 8-Queens.
   - Program 2 (a) appears under the title "8-Puzzle Using Depth-First Search (DFS)". Its observation book page describes DFS, but the code orders states by `g + Manhattan distance`.
3. **Reconstructing the code from the document.** The program text was extracted from the record. Every code line in this repository was checked automatically against the record's text. The only changes are listed here, and none of them changes the logic:
   - Indentation was lost in the document layout, so it was rebuilt from the program structure. In Program 8, the three rule blocks are placed inside the `while` loop, next to the `for fact in KB` loop. This nesting does not change the output.
   - Lines that were left blank where comments had been lost were removed or collapsed.
   - In Program 9, the `□` symbol is drawn as a shape in the document and was restored as a character.
   - The `[cite: N]` markers that had been pasted into the vacuum cleaner comments were removed.
   - A two-line header comment was added to each file.
4. **Observation book.** In the record, the observation page placed under Program 11 is a second page for FOL Resolution. It is stored here as [observation-book/program09_resolution_2.jpg](observation-book/program09_resolution_2.jpg). The record has no observation page for CNF.

## Repository structure

```
AI5F/
├── README.md
├── program01_tic_tac_toe.py
├── program01b_vacuum_cleaner_two_rooms.py
├── program01c_vacuum_cleaner_four_rooms.py
├── program02_iterative_deepening_dfs.py
├── program02a_8_puzzle.py
├── program03_a_star_search.py
├── program04_hill_climbing_8_queens.py
├── program05_simulated_annealing.py
├── program06_propositional_logic_entailment.py
├── program07_fol_unification.py
├── program08_fol_forward_chaining.py
├── program09_fol_resolution.py
├── program10_alpha_beta_pruning.py
├── program11_fol_to_cnf.py
├── outputs/            # Output screenshots from the lab record, plus transcriptions (outputs/README.md)
└── observation-book/   # Handwritten algorithm pages from the observation book
```
