def valid_board_size(size : str) -> bool:
    if not size.isdigit() or int(size) % 2 != 0 or not (2  < int(size) < 9):
        return False
    return True


def valid_indexes(board, indexes : str) -> bool:
    length = board
    indexes = indexes.split(' ')
    print(indexes)

    if len(indexes) != 4:
        print('sum')
        return False

    for i in indexes:
        if not i.isdigit():
            print('digit')
            return False

    a = int(indexes[0]) - 1
    b = int(indexes[1]) - 1
    c = int(indexes[2]) - 1
    d = int(indexes[3]) - 1

    if a > length or b > length or c > length or d > length:
        print('len')
        return False

    indexes = ([a, b], [c, d])
    return indexes


def is_there_Xes(board) -> bool:
    for row in board:
        if 'x' in row:
            return True
    return False


def check_cards_fit(card1 : str, card2 : str) -> bool:
    if card1 == card2:
        return True
    return False