from csp import *
from copy import deepcopy
import util


def Backtracking_Search(csp, gui=None, inference='MAC'):
    """
    inference: 'MAC' (Maintaining Arc Consistency) or 'FC' (Forward Checking)
    """
    if not AC3(csp):
        return "FAILURE"

    assignment = {}
    for var in csp.variables:
        if len(csp.values[var]) == 1:
            assignment[var] = csp.values[var]
    
    if gui: gui.update(assignment, delay=0.5)

    result = Recursive_Backtracking(assignment, csp, gui, inference)

    if result is None:
        return "FAILURE"
        
    return result

def Recursive_Backtracking(assignment, csp, gui=None, inference='MAC'):
    """
    Recursive function that supports both MAC and Forward Checking.
    """
    if isComplete(assignment, csp):
        return assignment

    var = Select_Unassigned_Variables(assignment, csp)

    for value in Order_Domain_Values(var, assignment, csp):
        if isConsistent(var, value, assignment, csp):
            
            assignment[var] = value
            if gui: gui.update(assignment, delay=0.0)
            
            local_csp = deepcopy(csp)
            local_csp.values[var] = value 
            
            is_valid_move = True
            
            if inference == 'MAC':
                if not AC3(local_csp):
                    is_valid_move = False
                    
            elif inference == 'FC':
                for neighbor in local_csp.peers[var]:
                    if value in local_csp.values[neighbor]:
                        local_csp.values[neighbor] = local_csp.values[neighbor].replace(value, '')
                        if len(local_csp.values[neighbor]) == 0:
                            is_valid_move = False
                            break
            # ---------------------------
            
            if is_valid_move:
                result = Recursive_Backtracking(assignment, local_csp, gui, inference)
                if result is not None and result != "FAILURE":
                    return result
            
            del assignment[var]
            if gui: gui.update(assignment, delay=0.0)

    return None
def AC3(csp):
    queue = []
    for var in csp.variables:
        for peer in csp.peers[var]:
            queue.append((var, peer))
    while queue:
        (Xi, Xj) = queue.pop(0)
        if Revise(csp, Xi, Xj):
            if len(csp.values[Xi]) == 0:
                return False
            for Xk in csp.peers[Xi]:
                if Xk != Xj:
                    queue.append((Xk, Xi))
    return True

def Revise(csp, Xi, Xj):
    revised = False
    values_i = list(csp.values[Xi])
    for x in values_i:
        if len(csp.values[Xj]) == 1 and x in csp.values[Xj]:
            csp.values[Xi] = csp.values[Xi].replace(x, '')
            revised = True
    return revised

def Order_Domain_Values(var, assignment, csp):
    return csp.values[var]

def Select_Unassigned_Variables(assignment, csp):
    unassigned = [v for v in csp.variables if v not in assignment]
    mrv_var = min(unassigned, key=lambda var: len(csp.values[var]))
    return mrv_var

def isComplete(assignment, csp):
    return len(assignment) == len(csp.variables)

def isConsistent(var, value, assignment, csp):
    for neighbor in csp.peers[var]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    return True

def display(values):
    n = int(len(values) ** 0.5)
    base = int(n ** 0.5)
    digits = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    rows = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:n]
    cols = digits[:n]
    line = "-".join(["-" * (base * 2 + 2)] * base)
    print(f"\nSolution for {n}x{n} Grid:")
    for r, row in enumerate(rows):
        if r > 0 and r % base == 0:
            print(line)
        for c, col in enumerate(cols):
            if c > 0 and c % base == 0:
                print('|', end=' ')
            val = values.get(row + col, '.')
            print(f"{val} ", end='')
        print()
    print()

def write(values):
    n = int(len(values) ** 0.5)
    digits = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    rows = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:n]
    cols = digits[:n]
    sorted_vars = [r + c for r in rows for c in cols]
    output = ""
    for variable in sorted_vars:
        output = output + values.get(variable, ".")
    return output