import datetime as dt

def mark_cards(state, index1, index2):
    hide = state['hide_board']
    show = state['show_board']

    show[index1[0]][index1[1]] = hide[index1[0]][index1[1]]
    show[index2[0]][index2[1]] = hide[index2[0]][index2[1]]

    return state

