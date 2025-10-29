import os
import time
import utils.up_set as us
import utils.update as ud


def render_board(show, hide, indexes) -> None:

    show[indexes[0][0]][indexes[0][1]] = hide[indexes[0][0]][indexes[0][1]]
    show[indexes[1][0]][indexes[1][1]] = hide[indexes[1][0]][indexes[1][1]]


    for row in show:
        string = ''
        for col in row:
            string += str(col) + '   '
        print(string)

    show[indexes[0][0]][indexes[0][1]], show[indexes[1][0]][indexes[1][1]] = 'x', 'x'


def print_status(state : dict, indexes) -> None:
    show = state['show_board']
    hide = state['board']
    moves = state['steps']
    matches = state['matches']

    # if indexes:
    print('====' * len(show))
    render_board(show, hide, indexes)
    print(f'{'===' * len(show)}'
                f'you executed {moves} steps until yet.'
                f'you succeeded to discover {matches} same - cards until yet')
    # else:
    #     print('====' * len(show))
    #     for row in show:
    #         string = ''
    #         for col in row:
    #             string += str(col) + '   '
    #         print(string)
    #     print('====' * len(show))

def end_print(state :dict, time_after) -> None:
    print('end')