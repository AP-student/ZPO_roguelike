import math
import random

BIOME_SIZE = 5
BOARD_SIZE = 2 * BIOME_SIZE

class Biome:
    def __init__(self, offset_x, offset_y):
        self.__offset_x = offset_x
        self.__offset_y = offset_y
        self.__entities = []
        self.__biome_effects = []

    def offset_x(self): return self.__offset_x

    def offset_y(self): return self.__offset_y

    def entities(self): return self.__entities

    def biome_effects(self): return self.__biome_effects

    def generate_entities(self):
        no_of_monsters = math.random.randint(4, 7)
        no_of_chests = math.random.randint(1, 3)

    def is_in_biome(self, x, y):
        return (x >= self.offset_x() and x < self.offset_x() + BIOME_SIZE and y >= self.offset_y() and y < self.offset_y() + BIOME_SIZE)


class OrdinaryBiome(Biome):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

class FireBiome(Biome):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_entity_state()
        self.set_biome_effects()

    def set_entity_state(self):
        #jeśli potwór to co najmniej miniboss, to losuje dodanie atrybutu
        pass

    def set_biome_effects(self):
        #ustawia efekty biomu
        #self.__biome_effects = [Burn(1,1), Sight(1)] 
        pass   

class ForestBiome(Biome):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_entity_state()
        self.set_biome_effects()

    def set_entity_state(self):
        #jeśli potwór to co najmniej miniboss, to losuje dodanie atrybutu
        pass

    def set_biome_effects(self):
        #ustawia efekty biomu
        #self.__biome_effects = [Heal(1,1)]  
        pass

class UndergroundBiome(Biome):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_entity_state()
        self.set_biome_effects()

    def set_entity_state(self):
        #jeśli potwór to co najmniej miniboss, to losuje dodanie atrybutu
        pass

    def set_biome_effects(self):
        #ustawia efekty biomu
        #self.__biome_effects = [Sight(-1)] 
        pass

ALL_BIOMES = [OrdinaryBiome, FireBiome, ForestBiome, UndergroundBiome] #, Ice, Sea, Desert]

class Board:
    #LLM: Claude; QUARTER_OFFSETS i __init__
    # lewy górny róg każdej ćwiartki: (x, y)
    QUARTER_OFFSETS = [(0, 0), (BIOME_SIZE, 0),
                       (0, BIOME_SIZE), (BIOME_SIZE, BIOME_SIZE)]
 
    def __init__(self):
       
        biome_classes = random.choices(ALL_BIOMES, k=4)
        if len(biome_classes) != 4:
            raise ValueError("Plansza wymaga dokładnie czterech biomów.")
 
        self.__biomes = [cls(ox, oy)
                         for cls, (ox, oy) in zip(biome_classes, self.QUARTER_OFFSETS)]

    def biomes(self): return self.__biomes