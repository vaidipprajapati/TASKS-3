import math

# Print board
def print_board(board):
    for row in board:
        print(row)
    print()

# Check winner
def check_winner(board):
    # Rows & Columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != ' ':
            return board[0][i]
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]
    return None

# Check if moves left
def is_moves_left(board):
    for row in board:
        if ' ' in row:
            return True
    return False

# Minimax algorithm
def minimax(board, depth, is_max):
    winner = check_winner(board)
    if winner == 'X':
        return -10
    if winner == 'O':
        return 10
    if not is_moves_left(board):
        return 0

    if is_max:  # Computer (O)
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    best = max(best, minimax(board, depth+1, False))
                    board[i][j] = ' '
        return best
    else:  # User (X)
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    best = min(best, minimax(board, depth+1, True))
                    board[i][j] = ' '
        return best

# Find best move for computer
def find_best_move(board):
    best_val = -math.inf
    best_move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                move_val = minimax(board, 0, False)
                board[i][j] = ' '
                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val
    return best_move

# Main Game
def play_game():
    board = [[' ']*3 for _ in range(3)]
    print("Tic-Tac-Toe! You are X, Computer is O")
    print_board(board)

    for turn in range(9):
        if turn % 2 == 0:  # User turn
            x, y = map(int, input("Enter row and col (0-2 0-2): ").split())
            if board[x][y] == ' ':
                board[x][y] = 'X'
            else:
                print("Invalid move, try again!")
                continue
        else:  # Computer turn
            print("Computer's Move:")
            i, j = find_best_move(board)
            board[i][j] = 'O'

        print_board(board)

        winner = check_winner(board)
        if winner:
            print(f"{winner} wins!")
            return

    print("It's a Draw!")

# Run game
play_game()
