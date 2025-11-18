from util import *
import math

class csp:

    # INITIALIZING THE CSP
    def __init__(self, domain=None, grid=""):
        """
        Dynamic Sudoku Solver for N x N grids.
        Supports 4x4, 9x9, 16x16, etc.
        """
        if grid:
            n = int(math.sqrt(len(grid)))
        else:
            n = 9

        base = int(math.sqrt(n))

        full_digits = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        
        rows = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:n]
        
        cols = full_digits[:n]
        self.valid_digits = cols
        self.variables = cross(rows, cols)

        row_units = [cross(r, cols) for r in rows]
        col_units = [cross(rows, c) for c in cols]

        row_groups = [rows[i : i + base] for i in range(0, n, base)]
        col_groups = [cols[i : i + base] for i in range(0, n, base)]
        
        square_units = [cross(rs, cs) for rs in row_groups for cs in col_groups]
    
        self.unitlist = row_units + col_units + square_units
        self.units = dict((s, [u for u in self.unitlist if s in u]) for s in self.variables)
        self.peers = dict((s, set(sum(self.units[s], [])) - set([s])) for s in self.variables)
        
        self.values = self.getDict(grid)

    def getDict(self, grid=""):
        """
        Getting the string as input and returning the corresponding dictionary
        """
        i = 0
        values = dict()

        for cell in self.variables:
            char = grid[i]
            if char == '0' or char == '.':
                values[cell] = self.valid_digits
            else:
                values[cell] = char
            i = i + 1
        return values