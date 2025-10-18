# Echo Chamber — Experiments & Notes

## Ideas
- Messages have a parent-child structure.
- Time window W defines whether a message is echoed.
- Brute-force solution is O(n^2 * h), reliable for small n.
- Optimized DFS solution uses subtree timestamps and prunes irrelevant times.

## Observations
- Single root messages are handled by running DFS for each root.
- Messages outside W are ignored for echo checks.
- Edge cases:
  - W = 0 → no echoes.
  - Single node → 0 echoes.
  - Multiple roots → DFS per root.
- Benchmark shows optimized solution is much faster for n ~ 10^5.
