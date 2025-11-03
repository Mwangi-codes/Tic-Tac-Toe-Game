board = {'1': ' ', '2': ' ', '3': ' ',
         '4': ' ', '5': ' ', '6': ' ',
         '7': ' ', '8': ' ', '9': ' '}

board_keys = list(board.keys())

def printBoard(board):
    print(board['1'] + '|' + board['2'] + '|' + board['3'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['7'] + '|' + board['8'] + '|' + board['9'])

def game():
    turn = 'X'
    count = 0

    for i in range(10):
        printBoard(board)
        print("It's your turn,", turn, ". Move to which place?")

        move = input()

        if move not in board:
            print("Invalid move! Please choose 1-9.")
            continue

        if board[move] == ' ':
            board[move] = turn
            count += 1
        else:
            print("That place is already filled.\nMove to which place?")
            continue
        if count >= 5:
            if (board['1'] == board['2'] == board['3'] != ' ') or \
               (board['4'] == board['5'] == board['6'] != ' ') or \
               (board['7'] == board['8'] == board['9'] != ' ') or \
               (board['1'] == board['4'] == board['7'] != ' ') or \
               (board['2'] == board['5'] == board['8'] != ' ') or \
               (board['3'] == board['6'] == board['9'] != ' ') or \
               (board['1'] == board['5'] == board['9'] != ' ') or \
               (board['3'] == board['5'] == board['7'] != ' '):
                printBoard(board)
                print("\nGame Over.\n")
                print("**** " + turn + " won! ****")
                break

        if count == 9:
            printBoard(board)
            print("\nGame Over.\n")
            print("It's a Tie!")
            break

        turn = 'O' if turn == 'X' else 'X'


    restart = input("Do you want to play again? (y/n): ")
    if restart.lower() == 'y':
        for key in board_keys:
            board[key] = ' '
        game()

game()
