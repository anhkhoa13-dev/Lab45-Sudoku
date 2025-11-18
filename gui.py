import pygame
import time

class SudokuGUI:
    def __init__(self, csp, title="Sudoku Solving Visualization"):
        pygame.init()
        self.csp = csp
        

        self.n = int(len(csp.variables) ** 0.5) 
        self.base = int(self.n ** 0.5) 
        
        self.CELL_SIZE = 60
        self.WIDTH = self.CELL_SIZE * self.n
        self.HEIGHT = self.CELL_SIZE * self.n
        self.LINE_THICK = 4
        self.LINE_THIN = 1
        
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.BLUE = (50, 50, 255)  
        self.GREEN = (0, 200, 0)   
        self.RED = (255, 0, 0)     
        self.GRAY = (200, 200, 200)

        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption(title)
        self.font = pygame.font.SysFont('comicsans', 40)
        
        self.initial_assignment = {}
        for var in csp.variables:
            if len(csp.values[var]) == 1:
                self.initial_assignment[var] = csp.values[var]

    def draw_grid(self):
        self.screen.fill(self.WHITE)
        
        for i in range(self.n + 1):
            thickness = self.LINE_THICK if i % self.base == 0 else self.LINE_THIN
            
            pygame.draw.line(self.screen, self.BLACK, (0, i * self.CELL_SIZE), (self.WIDTH, i * self.CELL_SIZE), thickness)
            pygame.draw.line(self.screen, self.BLACK, (i * self.CELL_SIZE, 0), (i * self.CELL_SIZE, self.HEIGHT), thickness)

    def draw_numbers(self, assignment):
        rows_label = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:self.n]
        cols_label = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:self.n]

        for r, row_char in enumerate(rows_label):
            for c, col_char in enumerate(cols_label):
                var = row_char + col_char
                val = assignment.get(var, None)
                
                if val:
                    color = self.BLUE if var in self.initial_assignment else self.GREEN
                    text = self.font.render(str(val), 1, color)

                    x_pos = c * self.CELL_SIZE + (self.CELL_SIZE - text.get_width()) / 2
                    y_pos = r * self.CELL_SIZE + (self.CELL_SIZE - text.get_height()) / 2

                    self.screen.blit(text, (x_pos, y_pos))

    def update(self, assignment, delay=0.05):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        self.draw_grid()
        self.draw_numbers(assignment)
        pygame.display.update()
        
        if delay > 0:
            time.sleep(delay)

    def keep_open(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False