import PySimpleGUI as sg  # Part 1 - The import
from PySimpleGUI import *

board = ["  " for i in range(9)]


def save_board():
    global row0, row1, row2, row3
    row0 = "                                "
    row1 = "| {} | {} | {} |".format(board[0], board[1], board[2])
    row2 = "| {} | {} | {} |".format(board[3], board[4], board[5])
    row3 = "| {} | {} | {} |".format(board[6], board[7], board[8])

def player_move(icon, choice):
    
    choice = int(choice)
    
    if board[choice -1] == "  ":
        board[choice -1 ] = icon
    else:
        print()
        print("That space is taken!")

def is_victory(icon):
    if (board[0] == icon and board[1] == icon and board[2] == icon) or \
       (board[3] == icon and board[4] == icon and board[5] == icon) or \
       (board[6] == icon and board[7] == icon and board[8] == icon) or \
       (board[0] == icon and board[3] == icon and board[6] == icon) or \
       (board[1] == icon and board[4] == icon and board[7] == icon) or \
       (board[2] == icon and board[5] == icon and board[8] == icon) or \
       (board[0] == icon and board[4] == icon and board[8] == icon) or \
       (board[2] == icon and board[4] == icon and board[6] == icon):
        return True
    else:
        return False

def is_draw():
    if "  " not in board:
        return True
    else:
        return False


sg.theme("Dark Blue 9")

layout = [
    [(sg.Text("Click begin and then enter a number from 1-9, X starts first  ", size=[50, 1]))],
    [sg.Output(size=(80, 10), pad=((0,0), (0,10)))],
    [
        sg.Input(size=(70, 5)),
        sg.Button("SEND", button_color=(sg.YELLOWS[0], sg.BLUES[0])),
        sg.Button("BEGIN", button_color=(sg.YELLOWS[0], sg.GREENS[0])),
    ],
]

window = sg.Window("Locator", layout, default_element_size=(30, 2))

move = 0

while True:
    event, values = window.read()

    if event == WIN_CLOSED:
        break
    else:
        if event == "BEGIN":
            save_board()
            print(row0)
            print(row1)
            print(row2)
            print(row3)

        elif event == "SEND":
            move += 1 
            if move % 2 != 0:
                player_move("X", choice=values[0])
                save_board()
                print(row0)
                print(row1)
                print(row2)
                print(row3)
                if is_victory("X") == True:
                    print("X is the winner")
                elif is_draw() == True:
                    print("It is a draw")
                else:
                    print("      ")
            else:
                player_move("O", choice=values[0])
                save_board()
                print(row0)
                print(row1)
                print(row2)
                print(row3)
                if is_victory("O") == True:
                    print("O is the winner")
                elif is_draw() == True:
                    print("It is a draw")
                else:
                    print("      ")
        else:
            break
window.close()



