# THE FUNCTION WHICH SOLVES ALL THE SUDOKU PROBLEMS
from search import *
import time
import argparse
from csp import *

# Import GUI
try:
    from gui import SudokuGUI
    import pygame
    GUI_AVAILABLE = True
except ImportError:
    GUI_AVAILABLE = False
    print("Warning: Pygame not found. GUI disabled.")

if __name__ == "__main__":
    argument_parser = argparse.ArgumentParser(description="Sudoku Solving Problem")

    argument_parser.add_argument("--inputFile", type=str, help="Sudoku Input File")
    argument_parser.add_argument("--visual", action="store_true", help="Enable GUI visualization")
    
    args = argument_parser.parse_args()

    filename = args.inputFile
    visual_mode = args.visual

    array = []
    with open(filename, "r") as ins:
        for line in ins:
            array.append(line.strip())
    ins.close()
    
    i = 0
    boardno = 0
    start = time.time()
    f = open("output.txt", "w")
    
    for grid in array:
        if not grid: continue
        
        startpuzle = time.time()
        boardno = boardno + 1
        
        sudoku = csp(grid=grid)

        app = None
        if visual_mode and GUI_AVAILABLE:
            print(f"Visualizing Board {boardno}...")
            app = SudokuGUI(sudoku, title=f"Solving Board {boardno}")

            app.draw_grid()
            pygame.display.update()

        solved = Backtracking_Search(sudoku, gui=app)
        
        print("The board - ", boardno, " takes ", time.time() - startpuzle, " seconds")
        
        if solved != "FAILURE":
            print("After solving: ")
            display(solved)
            f.write(write(solved)+"\n")
            i = i + 1
            
            if app:
                time.sleep(2)

    f.close()

    print ("Number of problems solved is: ", i)
    print ("Time taken to solve the puzzles is: ", time.time() - start)