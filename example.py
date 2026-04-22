def initialize_board(size):
    board = [[' ' for _ in range(size)] for _ in range(size)]
    return board

def print_board(board):
    size = len(board)
    print('   ' + ' '.join(chr(65 + i) for i in range(size)))
    print(' ' + '-' * (4 * size + 1))
    for i in range(size):
        print(f'{i + 1} |', end=' ')
        for j in range(size):
            print(board[i][j], end=' | ')
        print(f'{i + 1}\n ' + '-' * (4 * size + 1))
    print('   ' + ' '.join(chr(65 + i) for i in range(size)))

def check_winner(board, player):
    size = len(board)
    # Check rows and columns for a win
    for i in range(size):
        if all(board[i][j] == player for j in range(size)) or all(board[j][i] == player for j in range(size)):
            return True
    # Check diagonals for a win
    if all(board[i][i] == player for i in range(size)) or all(board[i][size - i - 1] == player for i in range(size)):
        return True
    return False

def play_game():
    size = int(input("Enter the row/column number of the playing field (3, 5, 7): "))
    board = initialize_board(size)

    player1 = input("Enter a capital letter to represent player 1 (except O): ").upper()
    player2 = input("Enter a capital letter to represent player 2 (except O): ").upper()

    print_board(board)

    players = [player1, player2]
    current_player = 0

    while True:
        move_direction = input(f"Player {players[current_player]}, please enter the direction you want to move your own big stone (N, S, E, W, NE, NW, SE, SW): ").upper()

        # Implement the move logic here

        print_board(board)

        stone_location = input(f"Player {players[current_player]}, please enter the location where you want to place a small stone (like 1A): ").upper()

        # Implement the stone placement logic here

        print_board(board)

        if check_winner(board, players[current_player]):
            print(f"Player {players[current_player]} won the game.")
            break

        current_player = 1 - current_player  # Switch players

    play_again = input("Would you like to play again? (Y/N): ").upper()
    return play_again == 'Y'

# Main game loop
while play_game():
    pass

