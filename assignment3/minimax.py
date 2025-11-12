import math

from tic_tac_toe import Game

State = tuple[int, list[list[int | None]]]  # Tuple of player (whose turn it is),
                                            # and board
Action = tuple[int, int]  # Where to place the player's piece
"""
function MINIMAX-SEARCH(game, state) returns an action
    player <- game.TO-MOVE(state)
    value, move <- MAX-VALUE(game, state)
    return move
"""
def minimax_search(game: Game, state: State) -> Action | None:
    player = game.to_move(state)
    value, move = max_value(game, state)
    return move
"""
function MAX-VALUE(game, state) returns a (utility, move) pair
    if game.IS-TERMINAL(state) then return game.UTILITY(state, player), null
    v, move <- -∞
    for each a in game.ACTIONS(state) do
        v2, a2 <- MIN-VALUE(game, game.RESULT(state, a))
        if v2 > v then
            v, move <- v2, a
    return v, move
"""
def max_value(game: Game, state: State) -> tuple[float, Action]:
    if game.is_terminal(state): return game.utility(state, player), None
    v, move = -math.inf, -math.inf
    for a in game.actions(state):
        v2, a2 = min_value(game, game.result(state, a))
        if v2 > v:
            v, move = v2, a
    return v, move
"""
function MIN-VALUE(game, state) returns a (utility, move) pair
    if game.IS-TERMINAL(state) then return game.UTILITY(state, player), null
    v, move <- +∞
    for each a in game.ACTIONS(state) do
        v2, a2 <- MAX-VALUE(game, game.RESULT(state, a))
        if v2 < v then
            v, move <- v2, a
    return v, move
"""
def min_value(game: Game, state: State) -> tuple[float, Action]:
    if game.is_terminal(state): return game.utility(state, player), None
    v, move = math.inf,math.inf
    for a in game.actions(state):
        v2, a2 = max_value(game, game.result(state, a))
        if v2 < v:
            v, move = v2, a
    return v, move

game = Game()

state = game.initial_state()
print(f'state: {state}]')
game.print(state)
import time 
start = time.time()
while not game.is_terminal(state):
    player = game.to_move(state)
    action = minimax_search(game, state) # The player whose turn it is
                                            # is the MAX player
    print(f'P{player+1}\'s action: {action}')
    assert action is not None
    state = game.result(state, action)
    print(f'state: {state}]')
    game.print(state)
    print(time.time()-start)
    break