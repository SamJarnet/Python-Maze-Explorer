import os
from maze import *

COMPASS = ["N", "E", "S", "W"]


def create_runner(x: int = 0, y: int = 0, orientation: str = "N"):
    """
    Creates a runner with a specified position and orientation.

    Arguments:
    x -- The x-coordinate of the runner (default 0).
    y -- The y-coordinate of the runner (default 0).
    orientation -- The orientation of the runner (default "N").
    """
    return [[x, y], orientation]


def get_x(runner):
    """
    Gets the x-coordinate of the runner.

    Arguments:
    runner -- The runner containing the current position.
    """
    return (runner[0][0])


def get_y(runner):
    """
    Gets the y-coordinate of the runner.

    Arguments:
    runner -- The runner containing the current position.
    """
    return (runner[0][1])


def get_orientation(runner):
    """
    Gets the orientation of the runner.

    Arguments:
    runner -- The runner containing the current orientation.
    """
    return (runner[1])


def turn(runner, direction: str):
    """
    Turns the runner to the left or right based on the given direction.

    Arguments:
    runner -- The runner containing the current orientation.
    direction -- The direction to turn ("Left" or "Right").
    """
    if direction == "Left":
        runner[1] = COMPASS[(COMPASS.index(runner[1])-1) % 4]  # Turns left
    elif direction == "Right":
        runner[1] = COMPASS[(COMPASS.index(runner[1])+1) % 4]  # Turns right
    return runner


def forward(runner):
    """
    Moves the runner forward based on its current orientation.

    Arguments:
    runner -- The runner containing the current position and orientation.
    """
    directions = [[0, 1], [1, 0], [0, -1], [-1, 0]
                  ]  # Directional movements for N, E, S, W
    if runner[1] == "N" or runner[1] == "S":
        # Move vertically
        runner[0][1] += directions[COMPASS.index(runner[1])][1]
    elif runner[1] == "E" or runner[1] == "W":
        # Move horizontally
        runner[0][0] += directions[COMPASS.index(runner[1])][0]

    return runner


def sense_walls(runner, maze) -> tuple[bool, bool, bool]:
    """
    Senses the walls around the runner in the maze.

    Arguments:
    runner -- The runner containing the current position and orientation.
    maze -- The maze where the runner is located.
    """
    tile = (maze[get_dimensions(maze)[1]-get_y(runner)-1]
            [get_x(runner)])  # Get the tile at the runner's position
    left, front, right = False, False, False
    # Set respective values to true if a wall is there
    if COMPASS[(COMPASS.index(runner[1])-1) % 4] in tile:
        left = True
    if get_orientation(runner) in tile:
        front = True
    if COMPASS[(COMPASS.index(runner[1])+1) % 4] in tile:
        right = True
    return (left, front, right)


def go_straight(runner, maze):
    """
    Moves the runner straight if there is no wall in front of it.

    Arguments:
    runner -- The runner containing the current position and orientation.
    maze -- The maze where the runner is located.
    """
    if not sense_walls(runner, maze)[1]:  # Check if there's no wall in front of the runner
        runner = forward(runner)  # Move forward if no wall
    else:
        # Raise error if a wall is infront of the runner
        raise ValueError("There is a wall infront of the player.")
    return runner


def move(runner, maze):
    """
    Moves the runner according to the left hug algorithm.

    Arguments:
    runner -- The runner containing the current position and orientation.
    maze -- The maze where the runner is located.
    """
    # Start left
    turn(runner, "Left")
    moved = False
    count = 0
    code = []

    # Try to go straight and turn until it is possible
    while not moved:
        try:

            runner = go_straight(runner, maze)
            moved = True
        except ValueError:
            turn(runner, "Right")
            count += 1
    # Create move code
    if count == 3:
        code.insert(0, "RRF")
    elif count == 2:
        code.insert(0, "RF")
    elif count == 1:
        code.insert(0, "F")
    elif count == 0:
        code.insert(0, "LF")
    return (runner, "".join(code))


def explore(runner, maze, goal: tuple[int, int]) -> str:
    """
    Explores the maze by moving the runner until it reaches the goal.

    Arguments:
    runner -- The runner containing the current position and orientation.
    maze -- The maze where the runner is located
    """
    # Create path lists
    move_code = []
    pos_path = []

    # Set default goal
    if goal is None:
        goal = (get_dimensions(maze)[0]-1, get_dimensions(maze)[1]-1)

    # Move the runner until it reaches the goal and store its path and move code
    while runner[0] != [goal[0], goal[1]]:
        move_code.append(move(runner, maze)[1])
        pos_path.append(return_pos(runner))
    return (runner, move_code, pos_path)


def return_pos(runner):
    """
    Returns the current position of the runner as a tuple (x, y).

    Arguments:
    runner -- The runner object containing the current position.
    """
    return (get_x(runner), get_y(runner))


def print_maze(maze):
    """
    Prints the maze to the console in a readable format.

    Arguments:
    maze -- The maze to be printed.
    """
    os.system('cls' if os.name ==
              'nt' else 'clear')  # Clear terminal so runner can be seen moving 1 by 1 (testing purpose)
    for i in maze:
        print(i)  # Print each row
