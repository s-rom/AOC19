from intcode import IntcodeProgram

def create_grid(output):
    grid = []
    row = []
    for c in output:
        if c == 10:
            grid.append(row)
            row = []
        else:
            row.append(chr(c))

    grid = grid[:len(grid)-1]
    return grid

def valid_position(position, grid):
    row = position[0]
    column = position[1]
    total_rows = len(grid)
    total_columns = len(grid[0])
    return row>=0 and row<total_rows and column >=0 and column<total_columns

def is_intersection(position, grid):
    if not valid_position(position, grid):
        return False

    r_idx = position[0]
    c_idx = position[1]

    corners = [
        [r_idx + 1, c_idx],
        [r_idx - 1, c_idx],
        [r_idx, c_idx + 1],
        [r_idx, c_idx - 1]
    ]

    for corner in corners:
        if not valid_position(corner, grid):
            return False

        if grid[corner[0]][corner[1]] != '#':
            return False
    
    return True



def part1():
    program = IntcodeProgram("input17.txt")
    program.run_inputs([])
    output = program.get_output()
    grid = create_grid(output)
    total_rows = len(grid)
    total_columns = len(grid[0])

    intersections = []
    for r_idx in range(total_rows):
        for c_idx in range(total_columns):
            position = [r_idx, c_idx]
            # print(grid[r_idx][c_idx], end='')
            if is_intersection(position, grid):
                intersections.append(position)
        # print()

    result = 0
    for inter in intersections:
        r = inter[0]
        c = inter[1]

        result += c * r

    return result


print("Part1", part1())