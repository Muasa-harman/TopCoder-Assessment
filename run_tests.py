import subprocess
import os

def run_solution(filename, input_file):
    result = subprocess.run(
        ["python3", filename],
        stdin=open(input_file),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip()

def run_test(test_num):
    input_file = f"test_cases/{test_num}.in"
    expected_file = f"test_cases/{test_num}.out"

    with open(expected_file) as f:
        expected = f.read().strip()

    got_opt = run_solution("solution.py", input_file)
    got_bf = run_solution("solution_bf.py", input_file)

    print(f"\n Running test {test_num}...")
    print(f"Expected: {expected}")
    print(f"Optimized (solution.py): {got_opt}")
    print(f"Brute Force (solution_bf.py): {got_bf}")

    if got_opt == got_bf == expected:
        print("TEST PASSED...!")
        return True
    else:
        print("TEST FAILED...!")
        return False

def main():
    total_tests = 6
    passed = 0
    for i in range(1, total_tests + 1):
        if run_test(i):
            passed += 1

    print("\n========================")
    print(f"SUMMARY: {passed}/{total_tests} tests passed...!")
    print("========================")

if __name__ == "__main__":
    main()
