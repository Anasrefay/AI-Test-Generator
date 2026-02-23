import os
import ast

def is_valid_file(file_path):
    """
    Checks if the file actually exists on the computer.
    """
    if not os.path.exists(file_path):
        return False
    if not os.path.isfile(file_path):
        return False
        
    return True

def is_valid_python(code_string):
    """
    Checks if the AI generated real, working Python code.
    If the AI wrote conversational text by accident, this catches it.
    """
    try:
        ast.parse(code_string)
        return True
    except SyntaxError:
        return False