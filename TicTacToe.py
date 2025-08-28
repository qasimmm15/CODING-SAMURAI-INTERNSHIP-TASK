import math

# Initialize board
board = [" " for _ in range(9)]

def print_board():
    for i in range(3):
        row = board[i*3:(i+1)*3]
        print("|".join(row))
        if i < 2:
            print("-----")

def is_winner(player):
    # All winning combinations
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8], # rows
        [0,3,6], [1,4,7], [2,5,8], # cols
        [0,4,8], [2,4,6]           # diagonals
    ]
    for combo in win_conditions:
        if all(board[i] == player for i in combo):
            return True
    return False

def is_draw():
    return " " not in board

def minimax(is_maximizing):
    if is_winner("O"): return 1
    if is_winner("X"): return -1
    if is_draw(): return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

# Game loop
print("Tic-Tac-Toe (You = X, AI = O)")
print_board()

while True:
    # Player move
    move = int(input("Enter your move (1-9): ")) - 1
    if board[move] != " ":
        print("Invalid move. Try again.")
        continue
    board[move] = "X"

    if is_winner("X"):
        print_board()
        print("You win!")
        break
    if is_draw():
        print_board()
        print("It's a draw!")
        break

    # AI move
    best_move()

    print_board()

    if is_winner("O"):
        print("AI wins!")
        break
    if is_draw():
        print("It's a draw!")
        break
