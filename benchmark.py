import time
import matplotlib.pyplot as plt
from csp import csp
from search import Backtracking_Search

def run_benchmark(filename, num_puzzles=20):
    """
    Chạy so sánh giữa Forward Checking (FC) và MAC
    """
    # 1. Đọc dữ liệu
    puzzles = []
    with open(filename, "r") as f:
        lines = f.readlines()
        # Lấy num_puzzles bài đầu tiên
        for line in lines:
            if line.strip():
                puzzles.append(line.strip())
            if len(puzzles) >= num_puzzles:
                break
    
    print(f"Loaded {len(puzzles)} puzzles from {filename}")
    
    fc_times = []
    mac_times = []
    puzzle_indices = list(range(1, len(puzzles) + 1))

    # 2. Chạy benchmark
    for i, grid in enumerate(puzzles):
        print(f"Benchmarking Puzzle #{i+1}...")
        
        # --- Test Forward Checking ---
        sudoku_fc = csp(grid=grid)
        start_fc = time.time()
        Backtracking_Search(sudoku_fc, inference='FC')
        end_fc = time.time()
        fc_time = end_fc - start_fc
        fc_times.append(fc_time)
        
        # --- Test MAC ---
        sudoku_mac = csp(grid=grid)
        start_mac = time.time()
        Backtracking_Search(sudoku_mac, inference='MAC')
        end_mac = time.time()
        mac_time = end_mac - start_mac
        mac_times.append(mac_time)
        
        print(f" -> FC: {fc_time:.4f}s | MAC: {mac_time:.4f}s")

    plt.figure(figsize=(10, 6))
    
    plt.plot(puzzle_indices, fc_times, marker='o', linestyle='-', color='red', label='Forward Checking')
    plt.plot(puzzle_indices, mac_times, marker='s', linestyle='-', color='blue', label='MAC (AC-3)')
    
    plt.title(f'Runtime Comparison: FC vs MAC ({num_puzzles} Puzzles)')
    plt.xlabel('Puzzle Index (Difficulty Variance)')
    plt.ylabel('Time (seconds)')
    plt.legend()
    plt.grid(True)
 
    plt.savefig("benchmark_plot.png")
    print("\nDone! Benchmark plot saved as 'benchmark_plot.png'")
    plt.show()

if __name__ == "__main__":
    run_benchmark("data/magictour.txt", num_puzzles=3)