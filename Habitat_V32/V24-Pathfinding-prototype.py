import random
import time
import pygame
pygame.init()

screen = pygame.display.set_mode((707, 707))
pygame.display.set_caption("Habitat")
Space = [None]
Names = [None]
World_Entities = []

class Entity:
    def __init__(self, x = 0, y = 0, name = "", proximity = [None], life = 0, Food_intake = 0, Speed = 1):
        life = 0
        self.life = life
        self.Food_intake = Food_intake
        self.Speed = Speed
        type = 0
        proximity = []
        #Type 0 are non living while type 1 are creatures
        xtemp = 0
        ytemp = 0
        # simple method for dectecting if a location is occupied the for loop checks each element in space I call "locations" and if it is the same as temploc it will add 1 to same detecting an occupied space
        while x == 0 or y == 0:
            if x == 0:
                xtemp = random.randint(1, 100)
            if y == 0:
                ytemp = random.randint(1, 100)
            temploc = ((xtemp, ytemp))
            same = 0
            for locations in Space:
                if locations == temploc:
                    same += 1
            if same == 0 and x == 0:
                    x = xtemp
            if same == 0 and y == 0:
                    y = ytemp
        #Namer (This was causing the problems in V15 there are more than 100 entities that needs names)
        while name == "" and type == 0:
            tempname = "Entity" + str(random.randint(1, 10000))
            same_name = 0
            for names in Names:
                if names == tempname:
                    same_name += 1
            if same_name == 0:
                name = tempname
        self.x = x
        self.y = y
        self.name = name
        

        #Proximity detector
        proximity = []
        proximity.clear()
        temp_proxX = 0
        temp_proxY = 0
        while len(proximity) != 8:
             same_prox = 0
             temp_proxX = self.x + random.choice([-1, 0, 1])
             temp_proxY = self.y + random.choice([-1, 0, 1])
             temp_prox = (temp_proxX, temp_proxY)
             for prox in proximity:
                  if prox == temp_prox:
                       same_prox +=1
             if (self.x, self.y) == temp_prox:
                 same_prox += 1
             if same_prox == 0:
                  proximity.append(temp_prox)
                

        
        self.proximity = proximity
        Space.append((self.x,self.y))
        Names.append(name)


class Creatures(Entity):
    def __init__(self, x = 0, y = 0, name = "", proximity = [], life = 1, Food_intake = 0, Speed = 1):
        self.x = None
        self.y = None
        self.name = None
        self.proximity = None
        self.Food_intake = 0
        self.Speed = 1
        super().__init__(x, y, name, proximity,life, Food_intake, Speed)
        self.color = 'White'
    

    def move(self):
        #code below are movement
        self.life = 1
        for thingy in Space:
            if thingy == (self.x, self.y):
                Space.remove((self.x, self.y))
        same_move = 0
        temp_movex = self.x + random.choice([-1, 0, 1])
        temp_movey = self.y + random.choice([-1, 0, 1])
        for things in Space:
            if things == (temp_movex, temp_movey):
                same_move += 1
        global generation
#The code below this determines the minimum space a creature can move to  #The code below this determines the maximum space a creature can move to
        if same_move == 0 and ((temp_movex > 0 and temp_movey > 0) and (temp_movex < 100 and temp_movey < 100)) and self.Speed >= generation:
            self.x = temp_movex
            self.y = temp_movey
        Space.append((self.x, self.y))

        #Proximity detector
        proximity = []
        proximity.clear()
        temp_proxX = 0
        temp_proxY = 0
        while len(proximity) != 8:
             same_prox = 0
             temp_proxX = self.x + random.choice([-1, 0, 1])
             temp_proxY = self.y + random.choice([-1, 0, 1])
             temp_prox = (temp_proxX, temp_proxY)
             for prox in proximity:
                  if prox == temp_prox:
                       same_prox +=1
             if (self.x, self.y) == temp_prox:
                 same_prox += 1
             if same_prox == 0:
                  proximity.append(temp_prox)
        global Reality
        global World_Entities
        # tells what to do if it bumps with another entitiy
        #eating
        for thing1 in proximity:
            for thing2 in Space:
                if thing1 == thing2:
                    for enty in World_Entities:
                        if (enty.x, enty.y) == thing1 and isinstance(enty, Food):
                            World_Entities.remove(enty)
                            proximity.remove((enty.x, enty.y))
                            self.Food_intake += 1
        if self.Food_intake > 1:
            self.color = "Blue"
        if self.Food_intake == 1:
            self.color = "Yellow"



        #color
        creature_surface = pygame.Surface((1*7,1*7))
        creature_surface.fill(self.color)
        screen.blit(creature_surface,(self.x*7,self.y*7))

        

class Barrier(Entity):
    def __init__(self, x = 0, y = 0, name = "", proximity = [], life = 1):
        self.x = None
        self.y = None
        self.name = None
        self.proximity = None
        super().__init__(x, y, name, proximity,life)
        self.color = 'Red'
    

    def image(self):
          creature_surface = pygame.Surface((1*7,1*7))
          creature_surface.fill(self.color)
          screen.blit(creature_surface,(self.x*7,self.y*7))
                
class Food(Barrier):
    def __init__(self, x=0, y=0, name="", proximity=[], life=1):
        self.x = None
        self.y = None
        self.name = None
        self.proximity = None
        super().__init__(x, y, name, proximity, life)
        self.color = 'YellowGreen'

    def eaten(self):
        self.is_eaten = 0
        if self.eaten == 1:
            Space.remove(self.x, self.y)
            World_Entities.remove(self)

 

    
    



#Starting code for reality

World_Entities = [Creatures(x= 30, y= 4, Speed= 90), Food(41, 22), Barrier(1,1),
Barrier(2,1),
Barrier(3,1),
Barrier(4,1),
Barrier(5,1),
Barrier(6,1),
Barrier(7,1),
Barrier(8,1),
Barrier(9,1),
Barrier(10,1),
Barrier(11,1),
Barrier(12,1),
Barrier(13,1),
Barrier(14,1),
Barrier(15,1),
Barrier(16,1),
Barrier(17,1),
Barrier(18,1),
Barrier(19,1),
Barrier(20,1),
Barrier(21,1),
Barrier(22,1),
Barrier(23,1),
Barrier(24,1),
Barrier(25,1),
Barrier(26,1),
Barrier(27,1),
Barrier(28,1),
Barrier(29,1),
Barrier(30,1),
Barrier(31,1),
Barrier(32,1),
Barrier(33,1),
Barrier(34,1),
Barrier(35,1),
Barrier(36,1),
Barrier(37,1),
Barrier(38,1),
Barrier(39,1),
Barrier(40,1),
Barrier(41,1),
Barrier(42,1),
Barrier(1,2),
Barrier(3,2),
Barrier(4,2),
Barrier(6,2),
Barrier(9,2),
Barrier(18,2),
Barrier(23,2),
Barrier(38,2),
Barrier(39,2),
Barrier(40,2),
Barrier(41,2),
Barrier(42,2),
Barrier(1,3),
Barrier(9,3),
Barrier(10,3),
Barrier(11,3),
Barrier(14,3),
Barrier(16,3),
Barrier(17,3),
Barrier(18,3),
Barrier(21,3),
Barrier(22,3),
Barrier(23,3),
Barrier(38,3),
Barrier(42,3),
Barrier(1,4),
Barrier(4,4),
Barrier(5,4),
Barrier(6,4),
Barrier(11,4),
Barrier(14,4),
Barrier(16,4),
Barrier(38,4),
Barrier(42,4),
Barrier(1,5),
Barrier(6,5),
Barrier(9,5),
Barrier(11,5),
Barrier(12,5),
Barrier(14,5),
Barrier(16,5),
Barrier(18,5),
Barrier(20,5),
Barrier(21,5),
Barrier(22,5),
Barrier(23,5),
Barrier(26,5),
Barrier(27,5),
Barrier(28,5),
Barrier(29,5),
Barrier(30,5),
Barrier(31,5),
Barrier(32,5),
Barrier(33,5),
Barrier(34,5),
Barrier(35,5),
Barrier(36,5),
Barrier(38,5),
Barrier(40,5),
Barrier(41,5),
Barrier(42,5),
Barrier(1,6),
Barrier(2,6),
Barrier(6,6),
Barrier(9,6),
Barrier(11,6),
Barrier(16,6),
Barrier(18,6),
Barrier(19,6),
Barrier(20,6),
Barrier(23,6),
Barrier(25,6),
Barrier(26,6),
Barrier(30,6),
Barrier(36,6),
Barrier(42,6),
Barrier(1,7),
Barrier(4,7),
Barrier(5,7),
Barrier(6,7),
Barrier(7,7),
Barrier(8,7),
Barrier(9,7),
Barrier(11,7),
Barrier(13,7),
Barrier(14,7),
Barrier(23,7),
Barrier(30,7),
Barrier(34,7),
Barrier(36,7),
Barrier(37,7),
Barrier(38,7),
Barrier(39,7),
Barrier(40,7),
Barrier(42,7),
Barrier(1,8),
Barrier(4,8),
Barrier(9,8),
Barrier(11,8),
Barrier(19,8),
Barrier(20,8),
Barrier(23,8),
Barrier(34,8),
Barrier(40,8),
Barrier(42,8),
Barrier(1,9),
Barrier(4,9),
Barrier(5,9),
Barrier(6,9),
Barrier(7,9),
Barrier(9,9),
Barrier(14,9),
Barrier(16,9),
Barrier(20,9),
Barrier(22,9),
Barrier(23,9),
Barrier(26,9),
Barrier(27,9),
Barrier(28,9),
Barrier(29,9),
Barrier(30,9),
Barrier(31,9),
Barrier(33,9),
Barrier(34,9),
Barrier(36,9),
Barrier(37,9),
Barrier(38,9),
Barrier(39,9),
Barrier(40,9),
Barrier(42,9),
Barrier(1,10),
Barrier(2,10),
Barrier(7,10),
Barrier(9,10),
Barrier(10,10),
Barrier(11,10),
Barrier(12,10),
Barrier(13,10),
Barrier(14,10),
Barrier(18,10),
Barrier(19,10),
Barrier(20,10),
Barrier(23,10),
Barrier(24,10),
Barrier(25,10),
Barrier(34,10),
Barrier(38,10),
Barrier(42,10),
Barrier(1,11),
Barrier(9,11),
Barrier(13,11),
Barrier(19,11),
Barrier(23,11),
Barrier(26,11),
Barrier(32,11),
Barrier(34,11),
Barrier(38,11),
Barrier(40,11),
Barrier(41,11),
Barrier(42,11),
Barrier(1,12),
Barrier(2,12),
Barrier(9,12),
Barrier(13,12),
Barrier(19,12),
Barrier(23,12),
Barrier(26,12),
Barrier(28,12),
Barrier(29,12),
Barrier(30,12),
Barrier(31,12),
Barrier(32,12),
Barrier(33,12),
Barrier(34,12),
Barrier(35,12),
Barrier(36,12),
Barrier(37,12),
Barrier(38,12),
Barrier(40,12),
Barrier(42,12),
Barrier(1,13),
Barrier(2,13),
Barrier(3,13),
Barrier(4,13),
Barrier(5,13),
Barrier(6,13),
Barrier(7,13),
Barrier(9,13),
Barrier(11,13),
Barrier(12,13),
Barrier(14,13),
Barrier(23,13),
Barrier(28,13),
Barrier(30,13),
Barrier(35,13),
Barrier(38,13),
Barrier(40,13),
Barrier(42,13),
Barrier(1,14),
Barrier(7,14),
Barrier(14,14),
Barrier(15,14),
Barrier(16,14),
Barrier(18,14),
Barrier(19,14),
Barrier(20,14),
Barrier(21,14),
Barrier(22,14),
Barrier(23,14),
Barrier(24,14),
Barrier(25,14),
Barrier(26,14),
Barrier(30,14),
Barrier(31,14),
Barrier(33,14),
Barrier(34,14),
Barrier(35,14),
Barrier(38,14),
Barrier(39,14),
Barrier(40,14),
Barrier(42,14),
Barrier(1,15),
Barrier(5,15),
Barrier(7,15),
Barrier(8,15),
Barrier(10,15),
Barrier(11,15),
Barrier(14,15),
Barrier(16,15),
Barrier(20,15),
Barrier(28,15),
Barrier(30,15),
Barrier(33,15),
Barrier(42,15),
Barrier(1,16),
Barrier(5,16),
Barrier(11,16),
Barrier(16,16),
Barrier(20,16),
Barrier(22,16),
Barrier(23,16),
Barrier(26,16),
Barrier(27,16),
Barrier(28,16),
Barrier(30,16),
Barrier(33,16),
Barrier(35,16),
Barrier(37,16),
Barrier(38,16),
Barrier(39,16),
Barrier(40,16),
Barrier(42,16),
Barrier(1,17),
Barrier(2,17),
Barrier(3,17),
Barrier(4,17),
Barrier(5,17),
Barrier(7,17),
Barrier(8,17),
Barrier(9,17),
Barrier(10,17),
Barrier(11,17),
Barrier(14,17),
Barrier(15,17),
Barrier(16,17),
Barrier(17,17),
Barrier(18,17),
Barrier(20,17),
Barrier(22,17),
Barrier(26,17),
Barrier(33,17),
Barrier(35,17),
Barrier(36,17),
Barrier(37,17),
Barrier(42,17),
Barrier(1,18),
Barrier(4,18),
Barrier(17,18),
Barrier(20,18),
Barrier(22,18),
Barrier(26,18),
Barrier(28,18),
Barrier(29,18),
Barrier(30,18),
Barrier(31,18),
Barrier(32,18),
Barrier(33,18),
Barrier(37,18),
Barrier(40,18),
Barrier(42,18),
Barrier(1,19),
Barrier(4,19),
Barrier(5,19),
Barrier(6,19),
Barrier(7,19),
Barrier(8,19),
Barrier(12,19),
Barrier(15,19),
Barrier(16,19),
Barrier(17,19),
Barrier(20,19),
Barrier(21,19),
Barrier(22,19),
Barrier(26,19),
Barrier(30,19),
Barrier(33,19),
Barrier(37,19),
Barrier(40,19),
Barrier(42,19),
Barrier(1,20),
Barrier(4,20),
Barrier(11,20),
Barrier(12,20),
Barrier(13,20),
Barrier(15,20),
Barrier(26,20),
Barrier(30,20),
Barrier(33,20),
Barrier(35,20),
Barrier(36,20),
Barrier(37,20),
Barrier(38,20),
Barrier(39,20),
Barrier(40,20),
Barrier(42,20),
Barrier(1,21),
Barrier(4,21),
Barrier(19,21),
Barrier(23,21),
Barrier(25,21),
Barrier(26,21),
Barrier(30,21),
Barrier(33,21),
Barrier(35,21),
Barrier(40,21),
Barrier(42,21),
Barrier(1,22),
Barrier(4,22),
Barrier(6,22),
Barrier(7,22),
Barrier(10,22),
Barrier(11,22),
Barrier(12,22),
Barrier(13,22),
Barrier(23,22),
Barrier(26,22),
Barrier(27,22),
Barrier(28,22),
Barrier(30,22),
Barrier(35,22),
Barrier(36,22),
Barrier(37,22),
Barrier(38,22),
Barrier(40,22),
Barrier(42,22),
Barrier(1,23),
Barrier(10,23),
Barrier(15,23),
Barrier(16,23),
Barrier(17,23),
Barrier(18,23),
Barrier(19,23),
Barrier(20,23),
Barrier(21,23),
Barrier(22,23),
Barrier(23,23),
Barrier(25,23),
Barrier(26,23),
Barrier(30,23),
Barrier(33,23),
Barrier(38,23),
Barrier(40,23),
Barrier(41,23),
Barrier(42,23),
Barrier(1,24),
Barrier(10,24),
Barrier(23,24),
Barrier(26,24),
Barrier(30,24),
Barrier(40,24),
Barrier(42,24),
Barrier(1,25),
Barrier(3,25),
Barrier(4,25),
Barrier(5,25),
Barrier(6,25),
Barrier(7,25),
Barrier(8,25),
Barrier(10,25),
Barrier(12,25),
Barrier(13,25),
Barrier(15,25),
Barrier(21,25),
Barrier(23,25),
Barrier(26,25),
Barrier(30,25),
Barrier(33,25),
Barrier(40,25),
Barrier(42,25),
Barrier(1,26),
Barrier(8,26),
Barrier(15,26),
Barrier(17,26),
Barrier(18,26),
Barrier(19,26),
Barrier(20,26),
Barrier(21,26),
Barrier(22,26),
Barrier(23,26),
Barrier(24,26),
Barrier(25,26),
Barrier(26,26),
Barrier(30,26),
Barrier(33,26),
Barrier(34,26),
Barrier(35,26),
Barrier(36,26),
Barrier(37,26),
Barrier(38,26),
Barrier(40,26),
Barrier(42,26),
Barrier(1,27),
Barrier(6,27),
Barrier(8,27),
Barrier(9,27),
Barrier(10,27),
Barrier(11,27),
Barrier(12,27),
Barrier(17,27),
Barrier(19,27),
Barrier(24,27),
Barrier(38,27),
Barrier(42,27),
Barrier(1,28),
Barrier(6,28),
Barrier(12,28),
Barrier(15,28),
Barrier(17,28),
Barrier(19,28),
Barrier(20,28),
Barrier(21,28),
Barrier(23,28),
Barrier(24,28),
Barrier(26,28),
Barrier(27,28),
Barrier(29,28),
Barrier(30,28),
Barrier(36,28),
Barrier(38,28),
Barrier(39,28),
Barrier(41,28),
Barrier(42,28),
Barrier(1,29),
Barrier(9,29),
Barrier(15,29),
Barrier(25,29),
Barrier(28,29),
Barrier(31,29),
Barrier(36,29),
Barrier(42,29),
Barrier(1,30),
Barrier(9,30),
Barrier(10,30),
Barrier(11,30),
Barrier(12,30),
Barrier(13,30),
Barrier(15,30),
Barrier(25,30),
Barrier(31,30),
Barrier(33,30),
Barrier(34,30),
Barrier(35,30),
Barrier(36,30),
Barrier(38,30),
Barrier(39,30),
Barrier(40,30),
Barrier(41,30),
Barrier(42,30),
Barrier(1,31),
Barrier(13,31),
Barrier(25,31),
Barrier(31,31),
Barrier(36,31),
Barrier(40,31),
Barrier(42,31),
Barrier(1,32),
Barrier(8,32),
Barrier(9,32),
Barrier(11,32),
Barrier(13,32),
Barrier(14,32),
Barrier(15,32),
Barrier(16,32),
Barrier(17,32),
Barrier(18,32),
Barrier(26,32),
Barrier(30,32),
Barrier(36,32),
Barrier(42,32),
Barrier(1,33),
Barrier(11,33),
Barrier(27,33),
Barrier(29,33),
Barrier(33,33),
Barrier(34,33),
Barrier(35,33),
Barrier(36,33),
Barrier(37,33),
Barrier(38,33),
Barrier(39,33),
Barrier(40,33),
Barrier(42,33),
Barrier(1,34),
Barrier(11,34),
Barrier(28,34),
Barrier(40,34),
Barrier(42,34),
Barrier(1,35),
Barrier(8,35),
Barrier(9,35),
Barrier(10,35),
Barrier(11,35),
Barrier(20,35),
Barrier(40,35),
Barrier(41,35),
Barrier(42,35),
Barrier(1,36),
Barrier(20,36),
Barrier(42,36),
Barrier(1,37),
Barrier(20,37),
Barrier(22,37),
Barrier(23,37),
Barrier(24,37),
Barrier(28,37),
Barrier(29,37),
Barrier(31,37),
Barrier(32,37),
Barrier(33,37),
Barrier(35,37),
Barrier(36,37),
Barrier(42,37),
Barrier(1,38),
Barrier(18,38),
Barrier(20,38),
Barrier(22,38),
Barrier(24,38),
Barrier(28,38),
Barrier(31,38),
Barrier(33,38),
Barrier(35,38),
Barrier(37,38),
Barrier(40,38),
Barrier(42,38),
Barrier(1,39),
Barrier(18,39),
Barrier(19,39),
Barrier(20,39),
Barrier(22,39),
Barrier(23,39),
Barrier(25,39),
Barrier(27,39),
Barrier(28,39),
Barrier(31,39),
Barrier(32,39),
Barrier(33,39),
Barrier(35,39),
Barrier(37,39),
Barrier(40,39),
Barrier(42,39),
Barrier(1,40),
Barrier(40,40),
Barrier(41,40),
Barrier(42,40),
Barrier(1,41),
Barrier(42,41),
Barrier(1,42),
Barrier(2,42),
Barrier(3,42),
Barrier(4,42),
Barrier(5,42),
Barrier(6,42),
Barrier(7,42),
Barrier(8,42),
Barrier(9,42),
Barrier(10,42),
Barrier(11,42),
Barrier(12,42),
Barrier(13,42),
Barrier(14,42),
Barrier(15,42),
Barrier(16,42),
Barrier(17,42),
Barrier(18,42),
Barrier(19,42),
Barrier(20,42),
Barrier(21,42),
Barrier(22,42),
Barrier(23,42),
Barrier(24,42),
Barrier(25,42),
Barrier(26,42),
Barrier(27,42),
Barrier(28,42),
Barrier(29,42),
Barrier(30,42),
Barrier(31,42),
Barrier(32,42),
Barrier(33,42),
Barrier(34,42),
Barrier(35,42),
Barrier(36,42),
Barrier(37,42),
Barrier(38,42),
Barrier(39,42),
Barrier(40,42),
Barrier(41,42),
Barrier(42,42),]
Reality = 1
generation = 1

bilang = 500
while bilang != 0:
    World_Entities.append(Creatures(Speed= 100))
    bilang -= 1

while Reality == 1:
    starttime = time.perf_counter()

    generation += 1
    for everything in World_Entities:
        if hasattr(everything, "move"):
         everything.move()
        if hasattr(everything, "image"):
            everything.image()
        if hasattr(everything, "eaten"):
            everything.eaten()
    print(generation)
    if generation == 100:
        generation = 0

#code bellow detects if entities or creatures are in the same space
    if len(Space) != len(set(Space)):
        Reality = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()
    screen.fill((0, 0, 0))

    end = time.perf_counter()
    elapsed = end - starttime
    print(f"H* took {elapsed:.6f} seconds")
    time.sleep(0.001)




   

          



    
