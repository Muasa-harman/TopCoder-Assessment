# Echo Chamber

## Overview
"Echo Chamber" is a problem about **reply chains and temporal relationships** in a social platform.  
Each message may reply to an earlier one, forming threads. A message is considered **echoed** if a descendant replies within a specified **time window**.

This repository contains:
- **problem.md** — Full problem statement and input/output specification  
- **idea.md** — Concept evolution and design choices  
- **solution.py** — Optimized DFS solution (O(n log n))  
- **solution_bf.py** — Brute-force solution for validation  
- **generator.py** — Optional test case generator  
- **test_cases/** — Example inputs/outputs for testing  
- **requirements.json** — Resource constraints for running the problem  


## Folder Structure
.
├── problem.md
├── idea.md
├── solution.py
├── solution_bf.py
├── generator.py
├── test_cases/
│ ├── 1.in
│ ├── 1.out
│ └── ...
├── qwen/
│ ├── run_all.py
│ ├── run_01.py
│ ├── run_02.py
│ └── run_03.py
├── run_tests.py
├── requirements.json
└── README.md



## Running Solutions

### Single Test  && All Tests
```bash
python3 solution.py < test_cases/1.in
python3 solution_bf.py < test_cases/1.in

python3 run_tests.py
