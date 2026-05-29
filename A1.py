# Rat Escape Maze
# The rat can move freely through open paths until it reaches the exit.

maze = [
    ['#', '#', '#', '#', '#', '#', '#'],
    ['#', 'R', ' ', ' ', '#', 'E', '#'],
    ['#', '#', '#', ' ', '#', ' ', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', '#', '#', '#', '#', '#', '#']
]

# Directions
moves = {
    "w": (-1, 0),  # up
    "s": (1, 0),   # down
    "a": (0, -1),  # left
    "d": (0, 1)    # right
}

# Find rat position
def find_rat():
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 'R':
                return i, j

# Print maze
def print_maze():
    for row in maze:
        print(" ".join(row))
    print()

# Game loop
while True:
    print_maze()

    r, c = find_rat()

    move = input("Move (W=up, S=down, A=left, D=right): ").lower()

    if move not in moves:
        print("Invalid input!\n")
        continue

    dr, dc = moves[move]
    nr, nc = r + dr, c + dc

    # Check wall
    if maze[nr][nc] == '#':
        print("Wall! Try another direction.\n")
        continue

    # Check if exit reached
    if maze[nr][nc] == 'E':
        maze[r][c] = ' '
        maze[nr][nc] = 'R'

        print_maze()
        print("The rat escaped the maze!")
        break

    # Move rat
    maze[r][c] = ' '
    maze[nr][nc] = 'R'