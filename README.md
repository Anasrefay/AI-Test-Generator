# AI Unit Test Generator

A specialized CLI tool that generates high-quality Python unit tests for a single function using the Gemini API.

## Features
- **Security:** Sanitizes input by stripping comments and docstrings using AST parsing to prevent prompt injection.
- **Strict Scope:** Only processes files containing exactly one function.
- **Deterministic:** Enforced 0.0 temperature for analytical, non-creative code generation.

## How to Run

1. **Prerequisites:**
   - Ensure you have Python 3.12+ installed.
   - No external pip packages are required (uses built-in `urllib` and `ssl`).

2. **Setup:**
   - Create a `.env` file in the root directory.
   - Add your API key: `GEMINI_API_KEY=your_key_here`

3. **Execution:**
   Pass the path of the Python file you want to test:
   ```bash
   python main.py example.py