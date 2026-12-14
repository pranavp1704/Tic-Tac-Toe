
while True:

    # Reset board for a new game
    board = ['1','2','3',
             '4','5','6',
             '7','8','9']

    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    # Display the board
    def display_board():
        for i in range(0, 9, 3):
            print(board[i], "|", board[i+1], "|", board[i+2])
            if i < 6:
                print("---------")

    # Check winner
    def check_winner():
        for combo in winning_combinations:
            a = combo[0]
            b = combo[1]
            c = combo[2]

            if board[a] == board[b] == board[c]:
                if board[a] == 'X' or board[a] == 'O':
                    return board[a]

        return None

    moves = 0

    while True:

        # Player X
        while True:
            try:
                pos = int(input("Player X, choose a position (1-9): "))
            except ValueError:
                print("Please enter a number!")
                continue

            if pos < 1 or pos > 9:
                print("Invalid position! Choose between 1 and 9.")
                continue

            if board[pos-1] == 'X' or board[pos-1] == 'O':
                print("Position already occupied! Try again.")
            else:
                board[pos-1] = 'X'
                moves += 1
                break

        display_board()

        winner = check_winner()

        if winner:
            print(f"Player {winner} wins!")
            break

        if moves == 9:
            print("It's a draw!")
            break

        # Player O
        while True:
            try:
                pos = int(input("Player O, choose a position (1-9): "))
            except ValueError:
                print("Please enter a number!")
                continue

            if pos < 1 or pos > 9:
                print("Invalid position! Choose between 1 and 9.")
                continue

            if board[pos-1] == 'X' or board[pos-1] == 'O':
                print("Position already occupied! Try again.")
            else:
                board[pos-1] = 'O'
                moves += 1
                break

        display_board()

        winner = check_winner()

        if winner:
            print(f"Player {winner} wins!")
            break

        if moves == 9:
            print("It's a draw!")
            break

    # Play again option
    choice = input("Play again? (Y/N): ").upper()

    if choice != 'Y':
        print("Thanks for playing!")
        break
