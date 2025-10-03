"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_d = 0
    o_d = 0
    for r in board:
        for cell in r:
            if cell == X:
                x_d += 1
            elif cell == O:
                o_d += 1
    if (x_d == 0 and o_d == 0) or x_d <= o_d:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    act = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                act.add((i, j))
    return act

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    moves = [0,1,2]
    if action[0] not in moves or action[1] not in moves:
        raise ValueError()
    new_board = copy.deepcopy(board)
    if new_board[action[0]][action[1]] == EMPTY:
        new_board[action[0]][action[1]] = player(board)
        return new_board
    else:
        raise ValueError()


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    b = board
    for i in range(3):
            if b[i][0] != EMPTY and b[i][0] == b[i][1] == b[i][2]:
                return b[i][0]
            if b[0][i] != EMPTY and b[0][i] == b[1][i] == b[2][i]:
                return b[0][i]
    if b[1][1] != EMPTY and b[0][0] == b[1][1] == b[2][2]:
        return b[0][0]
    if b[1][1] != EMPTY and b[2][0] == b[1][1] == b[0][2]:
        return b[1][1]
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    flag = True
    for r in board:
        for cell in r:
            if cell == EMPTY:
                flag = False
    if winner(board) != None:
        flag = True
    return flag


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    end = winner(board)
    if  end == X:
        return 1
    elif end == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    q = player(board)
    b_act = None
    if q == X:
        b_act = max_value(board)[1]
    elif q == O:
        b_act = min_value(board)[1]

    return b_act


def max_value(board):
    v = -math.inf
    if terminal(board):
        return utility(board), None
    
    for action in actions(board):
        v_after = min_value(result(board, action))[0]
        if v_after > v:
            v = v_after
            b_act = action
    return v, b_act

def min_value(board):
    v = math.inf
    if terminal(board):
        return utility(board), None
    
    for action in actions(board):
        v_after = max_value(result(board, action))[0]
        if v_after < v:
            v = v_after
            b_act = action
    return v, b_act