# N Queens Problem using Backtracking

N = int(input("Enter number of queens: "))

board = [[0 for i in range(N)] for j in range(N)]

# Function to check whether queen can be placed
def safe(row, col):

    # Check upper column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


# Function to solve N Queens
def solve(row):

    if row == N:
        return True

    for col in range(N):

        if safe(row, col):

            board[row][col] = 1

            if solve(row + 1):
                return True

            # Backtracking
            board[row][col] = 0

    return False


# Main program
if solve(0):

    print("\nSolution:")
    for row in board:
        for col in row:
            if col == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

else:
    print("No solution exists")