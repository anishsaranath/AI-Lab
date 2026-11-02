import itertools
import re

def extract_variables(kb_expr, alpha_expr):
    vars_set = set(re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', kb_expr + " " + alpha_expr))
    reserved = {'and', 'or', 'not', 'True', 'False'}
    return sorted(list(vars_set - reserved))

def pythonize_expression(expr):
    expr = re.sub(r'\band\b', ' and ', expr, flags=re.IGNORECASE)
    expr = re.sub(r'\bor\b', ' or ', expr, flags=re.IGNORECASE)
    expr = re.sub(r'\bnot\b', ' not ', expr, flags=re.IGNORECASE)
    return expr

def evaluate_expression(expr, assignment):
    local_env = {var: bool(val) for var, val in assignment.items()}
    safe_expr = pythonize_expression(expr)
    try:
        return 1 if eval(safe_expr, {"__builtins__": None}, local_env) else 0
    except Exception:
        print(f"Error evaluating expression: {expr}")
        return 0

def check_entailment():
    print("Enter expressions using variables and operators (not, and, or). Use parentheses if needed.")
    kb_input = input("Enter Knowledge Base (KB) expression: ")
    alpha_input = input("Enter Query (alpha) expression: ")
    
    variables = extract_variables(kb_input, alpha_input)
    
    if not variables:
        print("No variables found in the expressions.")
        return

    header = " | ".join(variables) + " || KB | Alpha"
    print("\n" + header)
    print("-" * len(header))
    
    entails = True
    combinations = list(itertools.product([0, 1], repeat=len(variables)))
    
    for combo in combinations:
        assignment = dict(zip(variables, combo))
        
        kb_val = evaluate_expression(kb_input, assignment)
        alpha_val = evaluate_expression(alpha_input, assignment)
        
        row_str = " | ".join(str(assignment[v]) for v in variables)
        print(f"{row_str} ||  {kb_val}  |   {alpha_val}")
        
        if kb_val == 1 and alpha_val == 0:
            entails = False

    print("-" * len(header))
    if entails:
        print("\nResult: KB entails Alpha (KB |= Alpha) is TRUE.")
    else:
        print("\nResult: KB entails Alpha (KB |= Alpha) is FALSE.")

if __name__ == "__main__":
    check_entailment()
