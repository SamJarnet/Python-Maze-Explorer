
import csv
import argparse
from maze import create_maze, add_vertical_wall, add_horizontal_wall, get_dimensions
from runner import explore, create_runner


COMPASS = ["N", "E", "S", "W"]


def shortest_path(maze,  runner=[[0, 0], "N"], starting: tuple[int, int] = None, goal: tuple[int, int] = None, filename="") -> list[tuple[int, int]]:
    """
    Find the shortest path through the maze with left hug, record the path, and write exploration data to CSV and statistics to a text file.

    Arguments:
    maze -- The maze to be solved.
    runner -- The current position and orientation of the runner in the maze (default [0, 0], "N").
    starting -- The starting position in the maze is a tuple (x, y) (default None).
    goal -- The goal position in the maze as a tuple (x, y) (default None).
    filename -- The name of the maze file (default "").
    """
    # Check if the starting and goal positions are valid
    if starting[0] < 0 or starting[0] > get_dimensions(maze)[0]-1 or starting[1] < 0 or starting[1] > get_dimensions(maze)[1]-1:
        raise ValueError()
    if goal[0] < 0 or goal[0] > get_dimensions(maze)[0]-1 or goal[1] < 0 or goal[1] > get_dimensions(maze)[1]-1:
        raise ValueError()

    # Set default starting and goal positions if not provided

    if starting is None:
        starting = (0, 0)
    if goal is None:
        goal = (get_dimensions(maze)[0]-1, get_dimensions(maze)[1]-1)

    # Run the explore function to get the path and insert starting coordinate
    runner, move_code, path = explore(runner, maze, None)
    path.insert(0, starting)

    steps = len(move_code)  # Count the number of steps taken

    # Write exploration data to CSV file
    with open('exploration.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Step", "x-coordinate", "y-coordinate", "Actions"])
        for i in range(len(move_code)):
            writer.writerow([i+1, path[i][0], path[i][1], move_code[i]])

    # Detect repeated tiles in the path and collect points in each repeated section
    repeated_tile = []
    repeated = []
    for i in range(0, len(path)):
        if path.count(path[i]) > 1:
            if path[i] not in repeated:
                repeated.append(path[i])
                repeated_tile.append([path[i], i])
            else:
                for j in range(0, len(repeated_tile)):
                    if repeated_tile[j][0] == path[i]:
                        repeated_tile[j].append(i)

    # Get the regions for which repeated sections must be deleted
    if len(repeated_tile) > 0:
        regions = [(repeated_tile[0][1], repeated_tile[0][-1])]
        for i in range(1, len(repeated_tile)):
            num = 0
            for j in range(0, len(regions)):
                if repeated_tile[i][1] > regions[j][1]:
                    num += 1
                if num == len(regions):
                    regions.append((repeated_tile[i][1], repeated_tile[i][-1]))

    # Deletes repeated sections
        for i in range(0, len(regions)):
            deleted = regions[len(regions)-i-1]
            for j in range(1, deleted[-1]-deleted[0]+1):
                path.pop(deleted[0]+1)
                move_code.pop(deleted[0]+1)

    # Write the statistics of the shortest path to a text file
    with open("statistics.txt", "w") as file:
        file.writelines(f"{filename}\n")
        file.writelines(f"{str((steps/4)+len(path))}\n")
        file.writelines(f"{steps}\n")
        file.writelines(f"{path}\n")
        file.writelines(f"{len(path)}\n")

    return path


def maze_reader(maze_file: str):
    """
    Reads the maze from a file and builds the maze structure.

    Arguments:
    maze_file -- The path to the maze file.
    """
    try:
        with open(maze_file, "r") as file:

            lines = file.readlines()  # Read the lines from the maze file
            # Create a maze with correct dimensions
            maze = create_maze((len(lines[0])//2)-1, (len(lines)-1)//2)

            for i in range(1, len(lines)-1):
                line = (lines[i][1:-2])

                # Creates a wall if file has a hashtag in that index and is in the correct row/column
                for j in range(0, len(line)):
                    if line[j] == "#":
                        if i % 2 != 0:
                            add_vertical_wall(maze, get_dimensions(maze)[
                                1]-((i-1)//2)-1, (j+1)//2)
                        if j % 2 == 0:
                            add_horizontal_wall(
                                maze, (j+1)//2, get_dimensions(maze)[1]-((i-1)//2)-1)
            return (maze)

    except FileNotFoundError:
        raise IOError()  # Raise an error if there is a problem
    except Exception:
        raise ValueError()  # Raise an error for any other issues while reading


def main():
    """
    Main function to parse command line arguments and execute maze solving logic.
    """
    parser = argparse.ArgumentParser(
        description="ECS Maze Runner"
    )

    # Position argument
    parser.add_argument(
        "--starting",
        type=str,
        help='The starting position, e.g., "2, 1"',
        default=None
    )

    # Goal Argument
    parser.add_argument(
        "--goal",
        type=str,
        help='The goal position, e.g., "4, 5"',
        default=None
    )
    # Maze argument
    parser.add_argument(
        "maze",
        type=str,
        help="The name of the maze file, e.g., maze1.mz"
    )

    # Parse arguments
    args = parser.parse_args()

    # Read the maze file
    maze = maze_reader(args.maze)
    try:
        # Set starting position
        if args.starting:
            starting = (int(args.starting.split(",")[
                        0]), int(args.starting.split(",")[1]))
            # Create runner at the starting position
            runner = create_runner(starting[0], starting[1])
        else:
            runner = create_runner()
            starting = (0, 0)  # Default starting if no starting input

        if args.goal:
            goal = (int(args.goal.split(",")[
                        0]), int(args.goal.split(",")[1]))
        else:
            # Default goal if no goal input
            goal = get_dimensions(maze)[0]-1, get_dimensions(maze)[1]-1
    except ValueError or IOError:
        raise ValueError()  # Handle invalid input or parsing errors

    # Find and print the shortest path
    path = shortest_path(maze, runner, starting, goal, args.maze)
    print(path)


if __name__ == "__main__":
    main()  # Run the main function if the script is executed directly
