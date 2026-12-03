def getMatrix():
    matrix = []
    with open("input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip()
            if line:
                row = [x for x in line]
                matrix.append(row)
    return matrix

def getSquare(matrix, row, col):
    square = 0

    for i in range(col, len(matrix[0])):
        diff = 0
        if matrix[row][i] == "#":
            diff = i - col

        if diff > 0:
            if row + diff < len(matrix) and i < len(matrix[0]):
                if matrix[row + diff][col] == "#" and matrix[row + diff][i] == "#":
                    square += 1
    
    return square
        

def check_square_diagonal(matrix, row, col):
    square = 0
    for i in range(row+1, len(matrix)):
        for j in range(col + 1, len(matrix[0])):
            if matrix[i][j] == "#":
                x = i - row
                y = j - col
                if x > 0 and y > 0:
                    if row + y < len(matrix) and col - x >= 0 and i + y < len(matrix) and j - x >= 0:
                        if matrix[row + y][col - x] == "#" and matrix[i + y][j - x] == "#":
                            square += 1

    return square
    
if __name__ == "__main__":

    matrix = getMatrix()
    ans = 0
    rotated_ans = 0

    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1):
            if matrix[i][j] == '#':
                square = getSquare(matrix, i, j)
                ans += square

    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1):
            if matrix[i][j] == '#':
                square = check_square_diagonal(matrix, i, j)
                rotated_ans += square


    print(f"Part 1: {ans}")
    print(f"Part 2: {rotated_ans + ans}")

    
    