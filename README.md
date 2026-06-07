# 🧩 Maze BFS Visualizer

A visual BFS (Breadth-First Search) pathfinder built with Python and Tkinter.

## ✨ Features

- **Animated BFS traversal** — watch the algorithm explore the maze cell by cell
- **Shortest path highlight** — the optimal path is highlighted in green after the search
- **Wrong path visualization** — explored but unused paths are shown in red
- **Custom maze grid** — a hand-crafted 20×20 maze with a unique layout

## 🗺️ Color Legend

| Color       | Meaning            |
|-------------|--------------------|
| 🔵 Blue     | Start (`S`)        |
| 🔴 Red      | End (`E`)          |
| ⬛ Black    | Wall               |
| ⬜ White    | Open path          |
| 🩵 Light Blue | BFS visited cells |
| 🟢 Green    | Shortest path      |
| 🔴 Red      | Explored (wrong)   |

## 🚀 How to Run

Make sure you have Python 3 installed (Tkinter is included by default).

```bash
python ie.py
```

## 🧠 Algorithm

This project uses **BFS (Breadth-First Search)** which guarantees the shortest path in an unweighted grid maze.

1. Start from `S`
2. Explore all neighboring cells level by level using a queue
3. Track parent pointers to reconstruct the shortest path
4. Animate the full traversal, then highlight the optimal route

## 📁 File

- `ie.py` — Main script containing the maze, BFS logic, and Tkinter visualizer

## 🛠️ Dependencies

- Python 3.x
- `tkinter` (standard library)
- `collections.deque` (standard library)

## 📸 Preview

The visualizer opens a window and animates the BFS search automatically after a short delay.

---

Made with ❤️ by [Chirayu2605](https://github.com/Chirayu2605)
