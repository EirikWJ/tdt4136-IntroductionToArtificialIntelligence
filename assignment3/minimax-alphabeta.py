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








"""
function ALPHA-BETA-SEARCH(game, state) returns an action
    player <- game.TO-MOVE(state)
    value, move <- MAX-VALUE(game, state, -∞, +∞)
    return move
"""
def alpha_beta_search(game: Game, state: State) ->Action:
    player = game.to_move(state)
    value, move = max_value(game, state, -math.inf, math.inf, player)
    return move
"""
function MAX-VALUE(game, state, α, β) returns a (utility, move) pair
    if game.IS-TERMINAL(state) then return game.UTILITY(state, player), null
    v <- -∞
    for each a in game.ACTIONS(state) do
        v2, a2 <- MIN-VALUE(game, game.RESULT(state, a), α, β)
        if v2 > v then
            v, move <- v2, a
            α <- MAX (α, v)
        if v >= β then return v, move
    return v, move
"""
def max_value(game: Game, state: State, alpha, beta, player) -> tuple[float, Action]:
    if game.is_terminal(state): return game.utility(state, player), None
    v = -math.inf
    for a in game.actions(state):
        v2, a2 = min_value(game, game.result(state, a), alpha, beta, player)
        if v2 > v:
            v, move = v2, a 
            alpha = max(alpha, v)
        if v >= beta: return v,move
    return v, move
"""
function MIN-VALUE(game, state, α, β) returns a (utility, move) pair
    if game.IS-TERMINAL(state) then return game.UTILITY(state, player), null
    v <- +∞
    for each a in game.ACTIONS(state) do
        v2, a2 <- MAX-VALUE(game, game.RESULT(state, a), α, β)
        if v2 < v then
            v, move <- v2, a
            β <- MIN (β, v)
        if v <= α then return v, move
    return v, move
"""
def min_value(game: Game, state: State, alpha, beta, player) -> tuple[float, Action]:
    if game.is_terminal(state): return game.utility(state, player), None
    v = math.inf
    for a in game.actions(state):
        v2, a2 = max_value(game, game.result(state, a), alpha, beta, player)
        if v2 < v:
            v, move = v2, a
            beta = min(beta, v)
        if v <= alpha: return v, move
    return v, move