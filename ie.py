import tkinter as tk
from collections import deque
import time

CELL_SIZE = 40
DELAY = 30


maze = [
    ['S', 1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1],
    [0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   0,   0,   0,   1],
    [1,   1,   0,   1,   1,   1,   0,   1,   1,   1,   1,   0,   1,   0,   1,   1,   1,   1,   0,   1],
    [1,   1,   0,   0,   0,   1,   0,   0,   0,   0,   1,   0,   1,   0,   0,   0,   0,   1,   0,   1],
    [1,   1,   1,   1,   0,   0,   1,   1,   1,   0,   1,   0,   1,   1,   1,   1,   0,   1,   0,   1],
    [1,   0,   0,   0,   0,   0,   0,   0,   1,   0,   1,   0,   0,   0,   0,   1,   0,   1,   0,   1],
    [1,   0,   1,   0,   1,   1,   0,   0,   1,   0,   1,   1,   1,   1,   0,   1,   0,   1,   0,   1],
    [1,   0,   1,   0,   1,   0,   0,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   1,   0,   1],
    [1,   0,   1,   0,   1,   0,   1,   1,   0,   0,   1,   1,   0,   1,   1,   1,   0,   1,   0,   1],
    [1,   0,   1,   0,   1,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   1,   0,   0,   0,   1],
    [1,   0,   1,   0,   1,   1,   1,   1,   1,   1,   0,   0,   1,   1,   0,   1,   1,   1,   0,   1],
    [1,   0,   1,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   0,   0,   1],
    [1,   0,   1,   1,   1,   1,   1,   1,   1,   1,   1,   1,   0,   0,   1,   1,   1,   1,   1,   1],
    [1,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   0,   0,   0,   0,   1],
    [1,   1,   1,   0,   1,   1,   1,   1,   1,   1,   0,   1,   1,   1,   0,   0,   1,   1,   0,   1],
    [1,   0,   0,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   0,   0,   0,   0,   1,   0,   1],
    [1,   0,   1,   1,   1,   1,   1,   1,   0,   1,   0,   1,   1,   1,   1,   1,   0,   0,   0,   1],
    [1,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   0,   0,   0,   0,   1,   0,   0,   0,   1],
    [1,   1,   1,   1,   1,   1,   0,   1,   1,   1,   1,   1,   1,   1,   0,   1,   1,   1,   0,   0],
    [1,   1,   1,   1,   1,   1,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  'E'],
]

COLOR_MAP = {
    0: "white",   # Open path
    1: "black",   # Wall
    'S': "blue",  # Start
    'E': "red",   # End
    'visited': "lightblue",
    'path': "green",
    'wrong_path': "red"
}

class MazeVisualizer:
    def __init__(self, maze):
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])
        self.window = tk.Tk()
        self.window.title("Maze Escape")
        self.canvas = tk.Canvas(self.window, width=self.cols*CELL_SIZE, height=self.rows*CELL_SIZE)
        self.canvas.pack()
        self.cells = {}
        self.draw_maze()
        self.t = None
        self.j = None
        self.window.after(500, self.run_bfs_visual)
        self.window.mainloop()

    def draw_maze(self):
        for r in range(self.rows):
            for c in range(self.cols):
                x1 = c*CELL_SIZE
                y1 = r*CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                color = COLOR_MAP[self.maze[r][c]]
                rect = self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")
                self.cells[(r,c)] = rect

    def color_cell(self, pos, color):
        self.canvas.itemconfig(self.cells[pos], fill=color)
        self.window.update()

    def run_bfs_visual(self):
        start, end = None, None
        for r in range(self.rows):
            for c in range(self.cols):
                if self.maze[r][c] == 'S':
                    start = (r, c)
                elif self.maze[r][c] == 'E':
                    end = (r, c)

        queue = deque([start])
        visited = set([start])
        parent = {start: None}
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        found = False
        while queue:
            cur = queue.popleft()
            if cur != start:
                self.color_cell(cur, COLOR_MAP['visited'])
                time.sleep(DELAY/1000)
            if cur == end:
                found = True
                break
            for dr, dc in directions:
                nr, nc = cur[0] + dr, cur[1] + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    if self.maze[nr][nc] != 1 and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        parent[(nr, nc)] = cur
                        queue.append((nr, nc))

        if found:
            j_path = []
            cur = end
            while cur:
                j_path.append(cur)
                cur = parent[cur]
            j_path.reverse()

            # Get all reachable paths except shortest path
            all_paths = visited - set(j_path)

            # Animate t through all non-shortest path cells
            def animate_t(paths, j_path):
                paths = list(paths)
                i = 0

                def move_t():
                    nonlocal i
                    if i < len(paths):
                        self.color_cell(paths[i], COLOR_MAP['wrong_path'])
                        i += 1
                        self.window.after(DELAY, move_t)
                    else:
                        # After t finishes, color shortest path green
                        for pos in j_path:
                            self.color_cell(pos, COLOR_MAP['path'])
                            time.sleep(DELAY/1000)
                        tk.messagebox.showinfo("Maze", "Shorted path found!")

                move_t()

            animate_t(all_paths, j_path)

        else:
            print("No path found.")

if __name__ == "__main__":
    MazeVisualizer(maze)