def create_maze(width: int = 5, height: int = 5):
    """
    Creates a maze with specified dimensions, initializing the borders of the maze.

    Arguments:
    width -- The width of the maze (default 5).
    height -- The height of the maze (default 5).
    """
    maze = []
    for i in range(0, height):
        maze.append([])  # Create each empty column for the maze
        for j in range(0, width):
            maze[i].append([])  # Add row to each column
            # Fill borders with wall directions
            if i == 0:
                maze[i][j].append("N")
            if i == height-1:
                maze[i][j].append("S")
            if j == 0:
                maze[i][j].append("W")
            if j == width-1:
                maze[i][j].append("E")
    return (maze)


def add_horizontal_wall(maze, x_coordinate, horizontal_line):
    """
    Adds a horizontal wall at the specified x-coordinate and horizontal line in the maze.

    Arguments:
    maze -- The maze to add the wall to.
    x_coordinate -- The x-coordinate where the wall will be placed.
    horizontal_line -- The horizontal line (y-coordinate) where the wall will be placed.
    """
    horizontal_line = get_dimensions(
        maze)[1] - horizontal_line - 1  # Adjust for maze's coordinate system

    # Check if the wall already exists and add necessary walls
    if "S" not in maze[horizontal_line][x_coordinate]:
        maze[horizontal_line][x_coordinate].append("S")
        maze[horizontal_line+1][x_coordinate].append("N")
    else:
        print("wall already exists!")  # Inform if the wall already exists
    return maze


def add_vertical_wall(maze, y_coordinate, vertical_line):
    """
    Adds a vertical wall at the specified y-coordinate and vertical line in the maze.

    Arguments:
    maze -- The maze to add the wall to.
    y_coordinate -- The y-coordinate where the wall will be placed.
    vertical_line -- The vertical line (x-coordinate) where the wall will be placed.
    """
    y_coordinate = get_dimensions(
        maze)[1]-y_coordinate - 1  # Adjust for maze's coordinate system

    # Check if the wall already exists and add necessary walls
    if "W" not in maze[y_coordinate][vertical_line]:
        maze[y_coordinate][vertical_line].append("W")
        maze[y_coordinate][vertical_line-1].append("E")
    else:
        print("wall already exists!")  # Inform if the wall already exists
    return maze


def get_dimensions(maze) -> tuple[int, int]:
    """
    Gets the dimensions (width and height) of the maze.

    Arguments:
    maze -- The maze whose dimensions are returned
    """
    return (len(maze[0]), len(maze))


def get_walls(maze, x_coordinate: int, y_coordinate: int) -> tuple[bool, bool, bool, bool]:
    """
    Checks for walls in given tile coordinates.

    Arguments:
    maze -- The maze to check.
    x_coordinate -- The x-coordinate of the position to check.
    y_coordinate -- The y-coordinate of the position to check.
    """

    # Adjust for maze's coordinate system
    y_coordinate = get_dimensions(maze)[1]-y_coordinate - 1
    walls = ["N", "E", "S", "W"]
    # Initialize wall checks
    north_wall, east_wall, south_wall, west_wall = False, False, False, False
    wall_check = [north_wall, east_wall, south_wall, west_wall]
    tile = maze[y_coordinate][x_coordinate]  # Get the current tile

    # Check for each wall type in the tile

    for i in range(0, len(tile)):
        if tile[i] in walls:
            wall_check[walls.index(tile[i])] = True  # Mark if wall exists
    return tuple(wall_check)
