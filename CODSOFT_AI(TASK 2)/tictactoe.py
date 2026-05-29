import math

board = [" " for _ in range(9)]

def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner(b):
    win_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, c, d in win_positions:
        if b[a] == b[c] == b[d] and b[a] != " ":
            return b[a]

    if " " not in b:
        return "Draw"

    return None

def minimax(b, is_ai_turn):
    winner = check_winner(b)

    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif winner == "Draw":
        return 0

    if is_ai_turn:
        best_score = -math.inf

        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = " "
                best_score = min(best_score, score)

        return best_score

def ai_move():
    best_score = -math.inf
    move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            
            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"

def player_move():
    while True:
        try:
            move = int(input("Enter position 1-9: ")) - 1

            if move < 0 or move > 8:
                print("Invalid position. Choose 1 to 9.")
            elif board[move] != " ":
                print("That position is already taken.")
            else:
                board[move] = "X"
                break

        except ValueError:
            print("Please enter a number.")

def play_game():
    print("TIC-TAC-TOE AI")
    print("You are X")
    print("AI is O")
    print("Positions are:")
    print()
    print("1 | 2 | 3")
    print("--+---+--")
    print("4 | 5 | 6")
    print("--+---+--")
    print("7 | 8 | 9")

    while True:
        print_board()

        player_move()

        if check_winner(board):
            break

        ai_move()

        if check_winner(board):
            break

    print_board()

    winner = check_winner(board)

    if winner == "X":
        print("You win!")
    elif winner == "O":
        print("AI wins!")
    else:
        print("It's a draw!")

play_game()