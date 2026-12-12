winning_combinations = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def print_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

def check_winner(board):
    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None

def check_draw(board):
    return check_winner(board) is None and " " not in board

def evaluate(board):

    winner = check_winner(board)

    if winner == "O":
        return 10

    if winner == "X":
        return -10

    if check_draw(board):
        return 0

    return None

def get_available_moves(board):

    moves = []

    for i in range(9):

        if board[i] == " ":
            moves.append(i)

    return moves

def minimax(board, is_maximizing):

    # Base case
    score = evaluate(board)

    if score is not None:
        return score

    # AI's turn (MAX)
    if is_maximizing:

        best_score = -float("inf")

        for move in get_available_moves(board):

            board[move] = "O"

            score = minimax(board, False)

            board[move] = " "

            best_score = max(best_score, score)

        return best_score

    # Human's turn (MIN)
    else:

        best_score = float("inf")

        for move in get_available_moves(board):

            board[move] = "X"

            score = minimax(board, True)

            board[move] = " "

            best_score = min(best_score, score)

        return best_score

def find_best_move(board):

    best_score = -float("inf")
    best_move = None

    for move in get_available_moves(board):

        # Temporarily place AI's symbol
        board[move] = "O"

        # Calculate the score
        score = minimax(board, False)

        # Restore the board
        board[move] = " "

        # Select the best move
        if score > best_score:
            best_score = score
            best_move = move

    return best_move
