import sys
from validator import is_valid_file
from parser import extract_function
from generator import generate_unit_test

# 1. CHECK CLI ARGUMENTS SAFELY
if len(sys.argv) < 2:
    print("Usage: python main.py <filepath>")
    sys.exit(1)

file_path = sys.argv[1]

# 2. VALIDATE THE FILE
if not is_valid_file(file_path):
    print("Error: Invalid file path.")
    sys.exit(1)

# 3. READ INPUT
with open(file_path, "r") as f:
    raw_source_code = f.read()

# 4. SANITIZE & VALIDATE (Strips comments, ensures 1 function)
clean_code = extract_function(raw_source_code)

if clean_code is None:
    print("Error: This tool only generates unit tests for functions.")
    sys.exit(1)

# 5. SEND TO LLM
tests = generate_unit_test(clean_code)

# 6. OUTPUT THE TESTS
print(tests)