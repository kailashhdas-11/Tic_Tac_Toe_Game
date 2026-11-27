"""
PS No. 59 - Tic-Tac-Toe
Two-player console game on a 3 x 3 board.
Positions are numbered 1-9:
    1 | 2 | 3
    4 | 5 | 6
    7 | 8 | 9
Player X always plays first.
"""

# All 8 winning lines (3 rows, 3 columns, 2 diagonals) using 1-based positions
WINNING_LINES = [
    (1, 2, 3), (4, 5, 6), (7, 8, 9),   # rows
    (1, 4, 7), (2, 5, 8), (3, 6, 9),   # columns
    (1, 5, 9), (3, 5, 7),              # diagonals
]


def new_board():
    """Return a fresh board: a list of 9 cells, each holding its position number."""
    return [str(i) for i in range(1, 10)]


def display_board(board):
    """Print the board in a 3 x 3 grid."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def take_move(board, player):
    """
    Ask the current player for a position until a valid, free one is given.
    Invalid input or an occupied cell does NOT change the turn.
    Returns the chosen position (1-9) after placing the mark.
    """
    while True:
        choice = input(f"Player {player}, choose a position (1-9): ").strip()

        # Validate: must be a whole number between 1 and 9
        if not choice.isdigit() or not (1 <= int(choice) <= 9):
            print("Invalid position. Enter a number from 1 to 9.")
            continue

        position = int(choice)

        # Validate: cell must not already be taken
        if board[position - 1] in ("X", "O"):
            print(f"Position {position} is already taken. Choose another position.")
            continue

        board[position - 1] = player
        return position


def check_win(board, player):
    """
    Check all 8 winning lines. Returns the winning line as a tuple
    (e.g. (1, 2, 3)) if `player` has won, otherwise None.
    """
    for a, b, c in WINNING_LINES:
        if board[a - 1] == player and board[b - 1] == player and board[c - 1] == player:
            return (a, b, c)
    return None


def check_draw(board):
    """The game is a draw when every cell is filled (and nobody has won)."""
    for cell in board:
        if cell not in ("X", "O"):
            return False
    return True


def play_game():
    """Play one full game."""
    board = new_board()
    player = "X"          # X always starts
    moves = 0

    display_board(board)

    while True:
        take_move(board, player)
        moves += 1
        display_board(board)

        line = check_win(board, player)
        if line:
            print(f"Player {player} wins!")
            print(f"Winning line: {line[0]}-{line[1]}-{line[2]}")
            return

        if check_draw(board):
            print(f"Board is full after {moves} moves.")
            print("It's a draw! No moves left.")
            return

        # Switch turn
        player = "O" if player == "X" else "X"


def ask_play_again():
    """Ask 'Play again? (y/n)' until a valid answer is given."""
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Please enter 'y' or 'n'.")


def main():
    print("=== TIC-TAC-TOE ===")
    print("Positions are numbered 1-9 (1-2-3 top row, 4-5-6 middle, 7-8-9 bottom).")
    print("Player X always plays first.")

    while True:
        play_game()
        if not ask_play_again():
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
