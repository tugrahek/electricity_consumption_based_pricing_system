def printGameBoard(board, size):
    for i in range(size + 2):
        for j in range(size + 2):
            if i == 0 or i == size + 1:
                if j == 0 or j == size + 1:
                    print(' ', end=' ')
                else:
                    print(letters[j-1], end=' ')
            else:
                if j == 0:
                    print(numbers[i-1], end='|')
                elif j == size + 1:
                    print(numbers[i-1], end=' ')
                else:
                    print(board[i-1][j-1], end='|')

        if i != size + 1:
            print("\n  " + "--" * size)


def checkMoveAvailability(playerLocation, size, board, movementsDict):
    movements = ['N', 'S', 'E', 'W', 'NE', 'NW', 'SE', 'SW']

    for each in movements[:]:
        player_row = playerLocation[0]
        player_col = playerLocation[1]

        player_row = player_row + movementsDict[each][0]
        player_col = player_col + movementsDict[each][1]

        if player_row < 0 or player_row > size-1 or player_col < 0 or player_col > size-1:
            movements.remove(each)
        else:
            if board[player_row][player_col] != ' ':
                movements.remove(each)

    return movements


def checkBlockAvailability(validBlockPositions, board):
    blockList = list(validBlockPositions.keys())

    for each in blockList.copy():
        if board[validBlockPositions[each][0]][validBlockPositions[each][1]] != ' ':
            blockList.remove(each)

    return blockList


def makeMove(board, size, player, move):
    board[player[1][0]][player[1][1]] = ' '
    player[1][0] = player[1][0] + move[0]
    player[1][1] = player[1][1] + move[1]
    board[player[1][0]][player[1][1]] = player[0]


def addBlock(board, block):
    board[block[0]][block[1]] = 'O'


def getLetter():
    letter_represent = input("Enter a  letter to represent: ")
    while letter_represent == "O":
        letter_represent = input("Incorrect data,please try again: ")
    return letter_represent


print("Welcome to the last move game ")
letters = "ABCDEFG"
numbers = "1234567"

while True:
    player1_name = getLetter()
    player2_name = getLetter()

    row_col = int(input("Enter the row/column number of the playing field(3,5,7):"))

    player1_location = [0, row_col // 2]
    player2_location = [row_col - 1, row_col // 2]

    """""for i in range (row_col):
        boardList=[[" "]*row_col]"""

    
    boardList = [[' '] * row_col for i in range(row_col)]

    boardList[player1_location[0]][player1_location[1]] = player1_name
    boardList[player2_location[0]][player2_location[1]] = player2_name

    printGameBoard(boardList, row_col)

    movementsDict = {'N': (-1, 0), 'S': (1, 0), 'E': (0, 1), 'W': (0, -1), 'NE': (-1, 1), 'NW': (-1, -1), 'SE': (1, 1), 'SW': (1, -1)}
    validBlockPositions = {}
    for i in range(row_col):
        for j in range(row_col):
            command = numbers[i] + letters[j]
            validBlockPositions[command] = (i, j)

    player1 = (player1_name, player1_location)
    player2 = (player2_name, player2_location)

    playerList = [player1, player2]

    noMoreMove = False
    while not noMoreMove:
        for players in playerList:
            currentMovePossibilities = checkMoveAvailability(players[1], row_col, boardList, movementsDict)
            if len(currentMovePossibilities) == 0:
                print(f"Game over. Player {players[0]} defeated ")
                noMoreMove = True
                break
            else:
                move = input(f"Player {players[0]}, please enter the direction you want to move your own big stone(N, S, E, W, NE, NW, SE, SW): ")
                while move not in currentMovePossibilities:
                    if move not in ['N', 'S', 'E', 'W', 'NE', 'NW', 'SE', 'SW']:
                        print("Wrong typing. Please enter one of them(N, S, E, W, NE, NW, SE, SW)")
                    else:
                        print("You cannot go to that direction. Make another choice")

                    move = input(f"Player {players[0]}, please enter the direction you want to move your own big stone(N, S, E, W, NE, NW, SE, SW): ")

                makeMove(boardList, row_col, players, movementsDict[move])
                printGameBoard(boardList, row_col)

                blocks = list(validBlockPositions.keys())

                blockPossibilities = checkBlockAvailability(validBlockPositions, boardList)

                blockPosition = input(f"Player {players[0]}, please enter the location where you want to place a small stone (like 1A):")
                while blockPosition not in blockPossibilities:
                    if blockPosition not in blocks:
                        print("Wrong input. Try again!")
                    else:
                        print("You cannot add a block there. Make another choice")

                    blockPosition = input(f"Player {players[0]}, please enter the location where you want to place a small stone (like 1A):")

                addBlock(boardList, validBlockPositions[blockPosition])
                printGameBoard(boardList, row_col)


    repeat = input("Do you want to play again(Y or N): ")
    while repeat not in ('Y','y', 'N','n'):
        print("Invalid input. Try again")
        repeat = input("Do you want to play again(Y or N): ")

    if repeat == 'N'or repeat =='n':
        break

