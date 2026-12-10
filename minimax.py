from dataclasses import dataclass
from time import perf_counter
from board import AI, HUMAN

def evaluate(state):
    a=len(state.moves(AI)); h=len(state.moves(HUMAN))
    return 3*a-4*h

@dataclass
class Stats:
    nodes: int=0
    cuts: int=0
    seconds: float=0
    value: float=0


def minimax(state, depth, alpha, beta, stats, prune=True):
    stats.nodes+=1
    moves=state.moves()
    if not moves:
        return (-10000-depth if state.turn==AI else 10000+depth), None
    if depth==0: return evaluate(state), None
    maximizing=state.turn==AI
    value=float('-inf') if maximizing else float('inf'); best=None
    children=[(m,state.child(m)) for m in moves]
    children.sort(key=lambda pair:evaluate(pair[1]), reverse=maximizing)
    for move, child in children:
        score,_=minimax(child,depth-1,alpha,beta,stats,prune)
        if best is None or (score>value if maximizing else score<value):
            value,best=score,move
        if maximizing: alpha=max(alpha,value)
        else: beta=min(beta,value)
        if prune and alpha>=beta:
            stats.cuts+=1; break
    return value,best


def choose(state, depth, prune=True):
    if not 1<=depth<=6: raise ValueError('Adâncimea trebuie să fie între 1 și 6')
    stats=Stats(); start=perf_counter()
    stats.value,move=minimax(state,depth,float('-inf'),float('inf'),stats,prune)
    stats.seconds=perf_counter()-start
    return move,stats


