# Outputs

**Yathin Dakshiraju - 1BF24CS336 - Artificial Intelligence (23CS5PCAIN)**

For each program, this page shows the output screenshot from my lab record and a text transcription of that screenshot, including the inputs typed at each prompt.

**Program 8 is the one exception.** Its screenshot in the record belongs to a different program, so its output was **reproduced** by running the program, and it is labelled that way on this page and inside the image.

[← Back to README](../README.md)

---

## Program 1 — Tic-Tac-Toe Game

**Source:** lab record screenshots

![Program 1 output, part 1](program01_output_1.jpg)
![Program 1 output, part 2](program01_output_2.jpg)
![Program 1 output, part 3](program01_output_3.jpg)

```text
TIC-TAC-TOE
You are X
AI is O

   |   |  
---+---+---
   |   |  
---+---+---
   |   |  

Enter position (1-9): 1

 X |   |  
---+---+---
   |   |  
---+---+---
   |   |  

AI is thinking...

 X |   |  
---+---+---
   | O |  
---+---+---
   |   |  

Enter position (1-9): 7

 X |   |  
---+---+---
   | O |  
---+---+---
 X |   |  

AI is thinking...

 X |   |  
---+---+---
 O | O |  
---+---+---
 X |   |  

Enter position (1-9): 6

 X |   |  
---+---+---
 O | O | X
---+---+---
 X |   |  

AI is thinking...

 X |   | O
---+---+---
 O | O | X
---+---+---
 X |   |  

Enter position (1-9): 9

 X |   | O
---+---+---
 O | O | X
---+---+---
 X |   | X

AI is thinking...

 X |   | O
---+---+---
 O | O | X
---+---+---
 X | O | X

Enter position (1-9): 2

 X | X | O
---+---+---
 O | O | X
---+---+---
 X | O | X

It's a draw!
```

## Program 1 (b) — Vacuum Cleaner Agent (two rooms)

**Source:** lab record screenshot

![Program 1 (b) output](program01b_output.jpg)

```text
Initial State -> Location: A, Rooms: {'A': 'dirty', 'B': 'dirty'}
Room A is dirty. Suck the dirt.
Marked Room A cleaned.
Move to room B.
Room B is dirty. Suck the dirt.
Marked Room B cleaned.
Stop. All rooms are clean.
```

## Program 1 (c) — Vacuum Cleaner Agent (four rooms)

**Source:** lab record screenshot

![Program 1 (c) output](program01c_output.jpg)

```text
Initial State -> Vacuum Position: A, Rooms: {'A': 'dirty', 'B': 'dirty', 'C': 'dirty', 'D': 'dirty'}
Room A is dirty. Action: suck dirt.
Marked Room A as clean.
Move right -> B
Room B is dirty. Action: suck dirt.
Marked Room B as clean.
Move down -> D
Room D is dirty. Action: suck dirt.
Marked Room D as clean.
Move left -> C
Room C is dirty. Action: suck dirt.
Marked Room C as clean.
Stop. All rooms are clean.
```

## Program 2 — 8-Puzzle Using Iterative Deepening DFS (IDDFS)

**Source:** lab record screenshot. The program searches a graph that the user enters, as in the record.

![Program 2 output](program02_output.jpg)

```text
Enter number of nodes: 4
Enter node name: A
Enter neighbors of A separated by spaces: B C
Enter node name: B
Enter neighbors of B separated by spaces: D
Enter node name: C
Enter neighbors of C separated by spaces: D
Enter node name: D
Enter neighbors of D separated by spaces:
Enter start node: A
Enter goal node: D
Enter maximum depth: 3
Path found: ['A', 'B', 'D']
Depth: 2
```

## Program 3 — A* Search for the 8-Puzzle

**Source:** lab record screenshot. In the record, this screenshot is printed with the code in the "8-Puzzle Using DFS" section.

![Program 3 output](program03_output.jpg)

```text
Enter start state (9 numbers, use 0 for blank):  1 2 3 4 0 6 7 5 8
Enter goal state (9 numbers): 1 2 3 4 5 6 7 8 0

Solution path:
Step 0
(1, 2, 3)
(4, 0, 6)
(7, 5, 8)

Step 1
(1, 2, 3)
(4, 5, 6)
(7, 0, 8)

Step 2
(1, 2, 3)
(4, 5, 6)
(7, 8, 0)

Total moves: 2
```

## Program 3 (b) — A* Search on a weighted graph

**Source:** lab record screenshot, printed under Program 3 in the record

![Program 3 (b) output](program03b_output.jpg)

```text
Enter number of nodes: 6
Enter node name: B
Enter heuristic value of B: 4
Enter node name: A
Enter heuristic value of A: 3
Enter node name: C
Enter heuristic value of C: 2
Enter node name: D
Enter heuristic value of D: 6
Enter node name: G
Enter heuristic value of G: 0
Enter node name: S
Enter heuristic value of S: 5
Enter number of edges: 8
Enter edge (node1 node2 cost): B A 2
Enter edge (node1 node2 cost): B D 5
Enter edge (node1 node2 cost): C D 3
Enter edge (node1 node2 cost): D G 2
Enter edge (node1 node2 cost): S G 10
Enter edge (node1 node2 cost): S A 1
Enter edge (node1 node2 cost): A C 1
Enter edge (node1 node2 cost): C G 4
Enter start node: S
Enter goal node: G
Path found: ['S', 'A', 'C', 'G']
Total cost: 6
```

## Program 4 — Hill Climbing for 8-Queens

**Source:** lab record screenshot. The starting board is random, so each run can print a different valid solution. Every run ends with `Heuristic: 0`.

![Program 4 output](program04_output.png)

```text
Solution: [3, 1, 4, 7, 5, 0, 2, 6]
Heuristic: 0

Chessboard:
. . . . . Q . .
. Q . . . . . .
. . . . . . Q .
Q . . . . . . .
. . Q . . . . .
. . . . Q . . .
. . . . . . . Q
. . . Q . . . .
```

## Program 5 — Simulated Annealing for 8-Queens

**Source:** lab record screenshot. The program minimises `f(x) = x²`, as in the record.

![Program 5 output](program05_output.jpg)

```text
Enter initial value: 10
Enter initial temperature: 100
Enter cooling rate (0 to 1): 0.9
Best solution: 0
Minimum value: 0
```

## Program 6 — Propositional Logic Entailment

**Source:** lab record screenshot

![Program 6 output](program06_output.png)

```text
TRUTH TABLE ENUMERATION

P Q R | Q->P P->!Q Q|R | KB
--------------------------------
F F F |   T    T    F | F
F F T |   T    T    T | T
F T F |   F    T    T | F
F T T |   F    T    T | F
T F F |   T    T    F | F
T F T |   T    T    T | T
T T F |   T    F    T | F
T T T |   T    F    T | F

ENTAILMENT RESULTS
KB entails R: YES
KB entails (R -> P): NO
KB entails (Q -> R): YES
```

## Program 7 — First-Order Logic Unification

**Source:** lab record screenshot

![Program 7 output](program07_output.png)

```text
Unification Successful!
Substitution Set: {'a': 'R', 'x': 'S'}
```

## Program 8 — First-Order Logic Forward Chaining

**Source: reproduced execution output, NOT a screenshot from the lab record.** The record's screenshot under Program 8 shows `Optimal value: 5`, which is Program 10's output, so it is not used. The image below was rendered from the actual output of `python program08_fol_forward_chaining.py`, run with Python 3.14.6 on 2026-12-08. The label is part of the image.

![Program 8 reproduced output](program08_output_reproduced.png)

```text
Query proved: Robert is a criminal.
```

## Program 9 — First-Order Logic Resolution

**Source:** lab record screenshot

![Program 9 output](program09_output.png)

```text
KNOWLEDGE BASE IN CNF

C1: ~Food(?x) OR Likes(John, ?x)
C2: Food(Apple)
C3: Food(Vegetables)
C4: ~Eats(?x, ?y) OR Killed(?x) OR Food(?y)
C5: Eats(Anil, Peanuts)
C6: Alive(Anil)
C7: ~Eats(Anil, ?x) OR Eats(Harry, ?x)
C8: ~Alive(?x) OR ~Killed(?x)
C9: Killed(?x) OR Alive(?x)
C10: ~Likes(John, Peanuts)

RESOLUTION PROCESS

Resolving C6 and C8
C11: ~Killed(Anil)

Resolving C4 and C5
C12: Killed(Anil) OR Food(Peanuts)

Resolving C12 and C11
C13: Food(Peanuts)

Resolving C1 and C13
C14: Likes(John, Peanuts)

Resolving C14 and C10
C15: EMPTY CLAUSE (□)

FINAL RESULT
Empty clause generated: □
Contradiction obtained.
QUERY PROVED SUCCESSFULLY!

John likes peanuts.
```

## Program 10 — Alpha-Beta Pruning

**Source:** lab record screenshot

![Program 10 output](program10_output.png)

```text
Optimal value: 5
```

## Program 11 — First-Order Logic to Conjunctive Normal Form (CNF)

**Source:** lab record screenshot

![Program 11 output](program11_output.png)

```text
Enter FOL statement: all x.(Person(x) -> exists y.(Heart(y) & Has(x,y)))
CNF: ((-Person(z2) | Heart(F1(z2))) & (-Person(z2) | Has(z2,F1(z2))))
```
