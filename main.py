import os
import timeit
import time
import utils.update as ud
import utils.up_set as us
import valids.validations as vd
from interface import inputing, printing


def play_game():
    start = timeit.timeit()
    print('Start:\n\n')
    size = inputing.input_board_size()

    state = us.init_game(size)
    show = state['show_board']
    hide = state['board']
    for i in hide:
        print(i)
    time.sleep(2.5)
    os.system('cls')

    while vd.is_there_Xes(state['show_board']):

        index = inputing.choice_indexes(len(show))
        printing.print_status(state, index)
        time.sleep(2.5)
        os.system('cls')

        card1 = hide[index[0][0]][index[0][1]]
        card2 = hide[index[1][0]][index[1][1]]

        if vd.check_cards_fit(card1, card2):
            ud.mark_cards(state, index[0], index[1])
            print('Good Job!!')
            state['matches'] += 1
        else:
            print('Maybe next time...')

        state['steps'] += 1

    end = timeit.timeit()
    print('Game time:', start - end)
    printing.end_print(state, start - end)


if __name__ == "__main__":
    play_game()