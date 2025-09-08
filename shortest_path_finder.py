"""A simple maze solver using breadth-first search (BFS) algorithm."""

import curses
from curses import wrapper
import queue
import time

# Define the maze structure
maze = [
    ["#", "#", "#", "#", "#", "#", "#", "O", "#"],
    ["#", " ", " ", " ", " ", " ", " ", " ", "#"],
    ["#", " ", "#", "#", " ", "#", "#", " ", "#"],
    ["#", " ", "#", " ", " ", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", "#", "#"],
    ["#", " ", " ", " ", " ", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "X", "#"]
]

# Function to print the maze and the current path
def print_maze(maze, stdscr, path=[]):
    BLUE = curses.color_pair(1)
    RED = curses.color_pair(2)

    # Print the maze with the path highlighted
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if (i, j) in path:
                stdscr.addstr(i, j*2, "X", RED) # Highlight the path
            else:
                stdscr.addstr(i, j*2, value, BLUE) # Print the maze

# Function to find the starting position in the maze
def find_start(maze, start):
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if value == start:
                return i, j
    return  None

# Function to find the shortest path using BFS
def find_path(maze, stdscr):
    start = 'O'
    end = 'X'
    start_pos = find_start(maze, start) # Find the start position
    q = queue.Queue()
    q.put((start_pos, [start_pos])) # Queue of tuples (position, path to position)
    visited = set() # Set of visited positions

    # BFS algorithm
    while not q.empty():
        current_pos, path = q.get()
        row, col = current_pos

        stdscr.clear()
        print_maze(maze, stdscr, path)
        time.sleep(0.5)
        stdscr.refresh()

        # Check if we reached the end
        if maze[row][col] == end:
            return path

        # Explore neighbors
        neighbours = find_neighbors(maze, row, col)
        for neighbour in neighbours:
            if neighbour in visited:
                continue
            r,c = neighbour
            if maze[r][c] == '#':
                continue

            # Add neighbor to the queue
            new_path = path + [neighbour]
            q.put((neighbour, new_path))
            visited.add(neighbour) # Mark neighbor as visited
    return None


# Function to find valid neighboring positions
def find_neighbors(maze, row, col):
    neighbours = []
    if row > 0: # Up
        neighbours.append((row - 1, col))
    if row + 1 < len(maze): # Down
        neighbours.append((row + 1, col))
    if col > 0: # Left
        neighbours.append((row, col - 1))
    if col + 1 < len(maze[0]): # Right
        neighbours.append((row, col + 1))
    return neighbours

# Main function to set up curses and run the maze solver
def main(stdscr):
    curses.init_pair(1, curses.COLOR_BLUE, curses.COLOR_BLACK) # Define color pairs
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK) # Define color pairs

    find_path(maze, stdscr) # Find and display the path
    stdscr.getch() # Wait for user input before exiting

# Run the main function within the curses wrapper
wrapper(main)