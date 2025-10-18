# Idea Development for "Echo Chamber"

### Initial Concept
The problem originated from a time-based graph scenario where **temporal and hierarchical relationships** both matter.  
Inspired by Twitter reply chains and the concept of an “echo” — when a message is referenced again within a short time.

### Rejected Ideas
1. **Direct parent-only echoes** — too easy (O(n))  
2. **Cycle detection variant** — reply trees have no cycles, so this was uninteresting  
3. **Global time replays** — reduced to DP with O(n²), inefficient

### Final Formulation
Added constraints to make the problem interesting:
- **Time window** (`W`)  
- **Ancestry condition** (must be a descendant)  
- Efficient **sliding-window traversal**

The problem now requires:
- Maintaining active ancestors within the window  
- Fast addition/removal as the time window slides  
- Avoiding redundant computations for ancestry

### Difficulty & Design
- Suitable for **Div2-Hard / Div1-Easy**  
- Common pitfalls for solvers:
  - Forgetting to remove expired timestamps  
  - Inefficient ancestry checks  
  - Confusion with parent indexing (`0` vs `1`-based)

**Optimal solution complexity:** O(n log n)
