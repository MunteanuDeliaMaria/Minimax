from dataclasses import dataclass
N = 7
HUMAN, AI = 0, 1
RAYS = []
for p in range(N*N):
    rays = []
    for dr, dc in ((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)):
        r,c = divmod(p,N); ray=[]
        r+=dr; c+=dc
        while 0<=r<N and 0<=c<N:
            ray.append(r*N+c); r+=dr; c+=dc
        rays.append(ray)
    RAYS.append(rays)

@dataclass(frozen=True)
class State:
    positions: tuple = (21,27)
    blocked: int = 0
    turn: int = HUMAN

    def moves(self, player=None):
        player = self.turn if player is None else player
        occupied = self.blocked | (1<<self.positions[0]) | (1<<self.positions[1])
        result=[]
        for ray in RAYS[self.positions[player]]:
            for p in ray:
                if occupied & (1<<p): break
                result.append(p)
        return result

    def play(self, target):
        if target not in self.moves(): raise ValueError('Mutare invalidă')
        return self.child(target)

    def child(self, target):
        pos=list(self.positions); old=pos[self.turn]; pos[self.turn]=target
        return State(tuple(pos), self.blocked | (1<<old), 1-self.turn)


def coord(p): return chr(65+p%N)+str(p//N+1)
