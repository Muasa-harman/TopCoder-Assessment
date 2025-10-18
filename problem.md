# Echo Chamber

## Problem Statement

In a large social platform, messages appear sequentially.  
Each message may reply to an earlier one, forming reply chains.

Formally, you are given:
- An integer `n` — number of messages (1 ≤ n ≤ 2×10⁵)
- An integer `W` — the time window (1 ≤ W ≤ 10⁹)
- An array `P[1..n]`, where `P[i]` is the index of the message that message `i` replies to (`0` means it starts a new thread)
- An array `T[1..n]` of timestamps (1 ≤ T[1] < T[2] < … < T[n] ≤ 10⁹)

A message `i` is said to be **echoed** if there exists a later message `j > i` such that:
1. `T[j] - T[i] ≤ W`, and  
2. message `i` is an ancestor of message `j` (directly or indirectly) in the reply chain.

The task is to count how many messages are echoed.


## Input

n W
P[1] P[2] ... P[n]
T[1] T[2] ... T[n]


- `n` and `W` are integers.
- `P[i]` — parent message index (0 if no parent).  
- `T[i]` — timestamp of message `i`. Timestamps are strictly increasing.


## Output

A single integer — the total number of echoed messages.


## Example

### Input
6 4
0 1 1 2 3 0
1 2 4 6 7 10


### Output
3


### Explanation

Messages 1, 2, and 3 each have at least one descendant reply within 4 units of time.

## Constraints

- 1 ≤ n ≤ 2×10⁵  
- 1 ≤ W ≤ 10⁹  
- 0 ≤ P[i] ≤ n  
- 1 ≤ T[i] ≤ 10⁹  
- T[i] < T[i+1] for all i
