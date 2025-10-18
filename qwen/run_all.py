import importlib.util
import os

def run_script(path):
    spec = importlib.util.spec_from_file_location("module.name", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    print(f"Finished {os.path.basename(path)}")
    print("-" * 40)

def main():
    scripts = [f for f in os.listdir('.') if f.startswith("run_") and f.endswith(".py")]
    print(f"Found {len(scripts)} scripts to run.")
    print("="*50)
    for script in sorted(scripts):
        print(f"Running {script}...!")
        run_script(script)

if __name__ == "__main__":
    main()
