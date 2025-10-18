# Echo Chamber — Solution

## Problem Reference
See the full problem description in [`problem.md`](problem.md).


## Problem Summary

You are given `n` messages, each with:
- `P[i]` — parent message index (`0` = no parent, otherwise replies to `P[i]`)
- `T[i]` — timestamp (integer)

and a time window `W`.

A message `i` is **echoed** if there exists a descendant `j` of `i` (direct or indirect reply) such that:
0 < T[j] - T[i] ≤ W


Output the total number of echoed messages.

## Example

### Input
6 4
0 1 1 2 3 0
1 2 4 6 7 10


### Output

**Explanation:** Messages 1, 2, and 3 each have descendant replies within the 4-unit time window.

## Approaches

### 1. Brute-force (`solution_bf.py`)

- **Idea:**  
  For each message `i`, check all other messages `j`. If `j` is a descendant of `i` (walk parents up) and `0 < T[j] - T[i] ≤ W`, mark `i` as echoed.

- **Complexity:**  
  O(n² × h), where `h` is the tree height. Works well for small `n`.

- **Pros:** Simple and reliable.  
- **Cons:** Too slow for large `n`.


### 2. Optimized DFS (`solution.py`)

- **Idea:**  
  Build a children adjacency list from `P`. For each root, run DFS that returns timestamps in the subtree. While merging timestamps from children, if any `t` satisfies `0 < t - T[u] ≤ W`, mark `u` echoed.

- **Pruning:**  
  Keep timestamps relevant only within `W` to reduce overhead.

- **Complexity:**  
  Near-linear in typical inputs. Worst-case depends on tree shape and timestamp spread.

- **Correctness:**  
  DFS guarantees all descendant timestamps are checked against `u`. If a descendant meets the echo condition, `u` is correctly marked.


## Edge Cases

- Single node (`n = 1`) → output `0`
- `W = 0` → no echoes, because `0 < ...` is strict
- Multiple roots → DFS run from each root
- Non-increasing timestamps → timestamps are independent of node index
- Parent index `0 ≤ P[i] ≤ n`


## Test Cases

Store each test in `test_cases/`:

- `k.in` — input  
- `k.out` — expected output

### Example

**test_cases/1.in**
6 4
0 1 1 2 3 0
1 2 4 6 7 10


**test_cases/1.out**

**Additional tests can be added up to `test_cases/6.in` and `test_cases/6.out`.**


## Running Solutions

### Single test && All tests
```bash
python3 solution.py < test_cases/1.in
python3 solution_bf.py < test_cases/1.in

python3 run_tests.py

