import valids.validations as vd

def input_board_size() -> int:
    size = input('Choose board size you want - only even number: ')
    while not vd.valid_board_size(size):
        size = input('invalid input. Try agin please: ')
    return int(size)



def choice_indexes(board_size) -> list[tuple[int, int]]:
    indexes = input('Enter 2 places on the board in this format: [x y][x y]  ')
    indexes = vd.valid_indexes(board_size, indexes)
    while not indexes:
        indexes = input('invalid input. Try agin please: ')
        indexes = vd.valid_indexes(board_size, indexes)

    return indexes

