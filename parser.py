import ast

class StandaloneStringStripper(ast.NodeTransformer):
    """
    This is the cleaner robot. It looks at every line of code.
    If it sees a string just floating by itself (like a docstring), 
    it deletes it to prevent prompt injection.
    """
    def visit_Expr(self, node):
        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            return None # Deletes the docstring
        return node

def extract_function(source_code):
    """
    Makes sure there is exactly one function, then cleans it.
    """
    try:
        # ast.parse automatically deletes all # comments!
        tree = ast.parse(source_code)
    except SyntaxError:
        return None
    
    # Find all the functions in the file
    functions = [
        node for node in tree.body
        if isinstance(node, ast.FunctionDef)
    ]

    # If there isn't exactly ONE function, return None (fail)
    if len(functions) != 1:
        return None

    func_node = functions[0]

    # Run the cleaner robot to delete docstrings
    stripper = StandaloneStringStripper()
    clean_func_node = stripper.visit(func_node)

    # Turn it back into text and return it
    return ast.unparse(clean_func_node)
