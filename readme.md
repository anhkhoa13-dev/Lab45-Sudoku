# Sudoku Solver - AI Lab (Constraint Satisfaction Problems)

A Sudoku solver using Constraint Satisfaction Problems (CSP) techniques, which supports solving (N x N) Sudoku & compares the performance of different inference strategies (Forward Checking vs. MAC) & visualizes the solving process.

## 🚀 Features

* **Algorithms:** Implements Backtracking Search combined with:
    * **AC-3 Pre-processing:** Prunes variable domains before the search begins.
    * **MAC (Maintaining Arc Consistency):** Propagates constraints after every assignment to prune future domains.
    * **Forward Checking (FC):** Checks constraints against immediate neighbors.
    * **MRV (Minimum Remaining Values):** Heuristic to select the most constrained variable first.
* **Dynamic N x N Support:** Automatically detects and solves 4x4, 9x9, and 16x16 grids based on the input string length.
* **GUI Visualization:** Visualizes the solving and backtracking process in real-time using `pygame`.
* **Benchmark:** A tool to compare the performance (runtime) between Forward Checking and MAC, generating analysis plots.

## 🛠 System Requirements

* Python 3.x
* Required libraries:

To install the necessary dependencies, run the following command:

```bash
pip install pygame matplotlib
````

## 📂 Directory Structure

  * `sudoku.py`: The main entry point to solve Sudoku puzzles.
  * `csp.py`: Defines the CSP class, models the Sudoku grid, variables, domains, and constraints.
  * `search.py`: Contains the search algorithms (Backtracking, AC-3, Forward Checking, MAC).
  * `gui.py`: Handles the graphical user interface using Pygame.
  * `benchmark.py`: Script to run performance comparisons and generate plots.
  * `util.py`: Helper functions.
  * `data/`: Directory containing input files (e.g., `euler.txt`, `magictour.txt`).

## 📖 Usage Instructions

### 1\. Standard Solver (Console Mode)

Run the following command to solve puzzles from a text file and output the results to the console/output file:

```bash
python sudoku.py --inputFile data/euler.txt
```

### 2\. Visualization Mode (GUI)

To watch the algorithm solve the puzzle step-by-step, add the `--visual` flag:

```bash
python sudoku.py --inputFile data/euler.txt --visual
```

*Note: The solving speed is intentionally delayed in visual mode to make the steps observable.*

### 3\. Solving Different Grid Sizes (4x4, 16x16)

The program automatically detects the grid size. For example, to solve a 4x4 puzzle:

```bash
python sudoku.py --inputFile data/test_4x4.txt --visual
```

### 4\. Benchmark (Performance Comparison)

To compare the runtime of **Forward Checking** vs. **MAC (AC-3)** on hard puzzles (`magictour.txt`) and generate a plot:

```bash
python benchmark.py
```

The results will be printed to the terminal, and a chart will be saved as `benchmark_plot.png`.

## 📝 Input File Format

The input file (e.g., `euler.txt`) must follow this format:

  * Each line represents one Sudoku puzzle.
  * Empty cells are represented by `0` or `.`.
  * **9x9 Example (81 chars):** `003020600900305001...`
  * **4x4 Example (16 chars):** `3410020000200143`

## 👨‍💻 Author

[Nguyen Viet Anh Khoa] - [ITCSIU22278]
Lab 4 & 5: Solving Sudoku with CSP