"""
Tic-Tac-Toe — Terminal Game
Two players, X and O, take turns. First to get 3 in a row wins!
"""


def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]


def print_board(board):
    print()
    print("     1   2   3")
    print("   +---+---+---+")
    for i, row in enumerate(board):
        print(f"  {i+1}| {row[0]} | {row[1]} | {row[2]} |")
        print("   +---+---+---+")
    print()


def check_winner(board, player):
    # Rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False


def is_board_full(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))


def get_move(board, player):
    while True:
        try:
            print(f"  Player {player}'s turn")
            row = int(input("  Enter row (1-3): ")) - 1
            col = int(input("  Enter col (1-3): ")) - 1
            if 0 <= row <= 2 and 0 <= col <= 2:
                if board[row][col] == " ":
                    return row, col
                else:
                    print("  ❌ That cell is already taken. Try again.\n")
            else:
                print("  ❌ Invalid input. Enter numbers between 1 and 3.\n")
        except ValueError:
            print("  ❌ Please enter a valid number.\n")


def play_game():
    print()
    print("  ╔══════════════════════╗")
    print("  ║   TIC-TAC-TOE  🎮    ║")
    print("  ╚══════════════════════╝")
    print("  Player 1 = X  |  Player 2 = O")

    board = create_board()
    players = ["X", "O"]
    turn = 0

    while True:
        player = players[turn % 2]
        print_board(board)

        row, col = get_move(board, player)
        board[row][col] = player

        if check_winner(board, player):
            print_board(board)
            print(f"  🏆 Player {player} wins! Congrats!\n")
            break

        if is_board_full(board):
            print_board(board)
            print("  🤝 It's a draw! Well played both!\n")
            break

        turn += 1

    again = input("  Play again? (y/n): ").strip().lower()
    if again == "y":
        play_game()
    else:
        print("\n  Thanks for playing! Good night 😴\n")


if __name__ == "__main__":
    play_game()
