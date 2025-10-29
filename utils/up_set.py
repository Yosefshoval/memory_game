import random

FORMS = ['🚗', '🚗', '🚄', '🚄', '🐴', '🐴', '🕊️', '🕊️', '👀', '👀',
         '👴', '👴', '🚴', '🚴', '♂️', '♂️', '🛌', '🛌', '🤞', '🤞',
         '🎁', '🎁', '🏀', '🏀', '🩴', '🩴', '🧵', '🧵', '🎖️', '🎖️',
         '🎻', '🎻', '📖', '📖', '✂️', '✂️', '⏲️', '⏲️', '📐', '📐',
         '🥙', '🥙', '🥟', '🥟', '🧃', '🧃', '🪹', '🪹', '🌳', '🌳',
         '✈️', '✈️', '♨️', '♨️', '🧯', '🧯', '🧻', '🧻', '🚽', '🚽',
         '💢', '💢', '⚕️', '⚕️', '⭕', '⭕', '🔅', '🔅', '🆗', '🆗',
         '🆙', '🆙', '↗️', '↗️', '↖️', '↖️', '🕟', '🕟']


def shuffle(board:list) -> list:
    board = board[:]
    for _ in range(500):

        r1 = random.randint(0, len(board) - 1)
        r2 = random.randint(0, len(board) - 1)
        r3 = random.randint(0, len(board) - 1)
        r4 = random.randint(0, len(board) - 1)

        if r1 == r2 and r3 == r4:
            continue

        board[r1][r3], board[r2][r4] = board[r2][r4], board[r1][r3]

    return board


def init_game(board_size):
    show_board = create_empty_board(board_size)
    hide_board = create_empty_board(board_size)
    hide_board = fill_board(hide_board, FORMS)
    mixed_board = shuffle(hide_board)

    state = {
        'board' : mixed_board,
        'show_board' : show_board,
        'steps' : 0,
        'matches' : 0,
        'size' : board_size
    }

    return state


def create_empty_board(size : int) -> list[list[int]]:
    board = []

    for i in range(size):
        row = []
        for j in range(size):
            row.append('x')
        board.append(row)

    return board

def fill_board(board :list, cards : list) -> list:
    length = len(board)

    counter = 0
    for row in range(length):
        for col in range(length):
            board[row][col] = cards[counter]
            counter += 1

    return board





