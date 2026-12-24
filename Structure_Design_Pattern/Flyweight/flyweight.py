import random
from abc import ABC , abstractmethod

class Sprite(ABC):
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def move(self, x: int, y: int):
        pass

class FigherRank:
    private = 0 
    sergent = 1
    major = 2


class Fighter(Sprite):
    def __init__(self , rank):
        self.rank = rank


    def draw(self):
        print(f"Drawing Fightter {self}")

    def move(self, x: int, y: int):
        print(f"Moving Fighter {self} to position {x} , {y}")


class FighterFactory:
    def __init__(self):
        self.fighters = []

    def get_fighter(self, rank: FigherRank):
        f = self.fighters[rank]

        if not f :
            f = Fighter(rank=rank)
            self.fighters[rank] = f
        return f

class Army:
    army = []

    def spawn_fighter(self, rank: FigherRank):
        self.army.append(Fighter(rank))

    def draw_army(self):
        for fighter in self.army:
            if fighter.rank == FigherRank.major:
                print("M ", end =" ")
            elif fighter.rank == FigherRank.sergent:
                print("S ",end=" ")
            else:
                print("P ",end=" ")


if __name__ == '__main__':
    army_size = 1000
    army = Army()

    for i in range(army_size):
        r = random.randrange(3)
        army.spawn_fighter(r)

    army.draw_army()