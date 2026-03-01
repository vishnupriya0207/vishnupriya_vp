import re
import math

def extract_parameters(recurrence):
    pattern = r"T\(n\)\s*=\s*(\d+)T\(n/(\d+)\)\s*\+\s*(.*)"
    match = re.match(pattern, recurrence.replace(" ", ""))
    
    if not match:
        return None
    
    a = int(match.group(1))
    b = int(match.group(2))
    f_n = match.group(3)
    
    return a, b, f_n


def get_polynomial_degree(f_n):
    if "n^" in f_n:
        return int(f_n.split("^")[1])
    elif "n" in f_n:
        return 1
    elif f_n.isdigit():
        return 0
    else:
        return None


def apply_master_theorem(a, b, f_n):
    log_value = math.log(a, b)
    degree = get_polynomial_degree(f_n)

    if degree is None:
        return "Cannot determine case", "Cannot determine complexity"

    if degree < log_value:
        case = "Case 1"
        complexity = f"Theta(n^{round(log_value,2)})"
    elif degree == log_value:
        case = "Case 2"
        complexity = f"Theta(n^{degree} log n)"
    else:
        case = "Case 3"
        complexity = f"Theta(n^{degree})"

    return case, complexity


def main():
    recurrence = input("Enter recurrence (example: T(n)=3T(n/3)+n^2): ")

    result = extract_parameters(recurrence)

    if not result:
        print("Invalid recurrence format!")
        return

    a, b, f_n = result
    case, complexity = apply_master_theorem(a, b, f_n)

    output_text = f"""
Extracted Parameters:
a = {a}
b = {b}
f(n) = {f_n}

Applicable Master Theorem Case:
{case}

Time Complexity:
{complexity}
"""

    print(output_text)

    with open("master_theorem_solver_output.txt", "w") as file:
        file.write(output_text)

    print("Results saved to master_theorem_solver_output.txt")


if __name__ == "__main__":
    main()