#Update Logs
#Simple mutation
#Improved pause feature and user interaction

#Problem Log

#Next update

import random
import time
import pygame
import Maze_Module
pygame.init()

screen = pygame.display.set_mode((707, 707))
pygame.display.set_caption("Habitat")
Space = {None}
Names = {None}
World_Entities = []

def simple_mutator(vals):
    if vals == 1:
        vals += 1
    return vals + random.choice([-1, 0, 1])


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
            if temploc in Space:
                same += 1
            if same == 0 and x == 0:
                    x = xtemp
            if same == 0 and y == 0:
                    y = ytemp
        #Namer (This was causing the problems in V15 there are more than 100 entities that needs names)
        while name == "" and type == 0:
            tempname = "Entity" + str(random.randint(1, 10000))
            same_name = 0
            if tempname in Names:
                same_name += 1
            if same_name == 0:
                name = tempname
        self.x = x
        self.y = y
        self.name = name
        

        #Proximity detector (Note it must have 9 elements in the set since None is an element)
        proximity = {None}
        proximity.clear()
        temp_proxX = 0
        temp_proxY = 0
        while len(proximity) != 8:
             same_prox = 0
             temp_proxX = self.x + random.choice([-1, 0, 1])
             temp_proxY = self.y + random.choice([-1, 0, 1])
             temp_prox = (temp_proxX, temp_proxY)
             if temp_prox in proximity:
                same_prox +=1
             if (self.x, self.y) == temp_prox:
                 same_prox += 1
             if same_prox == 0:
                  proximity.add(temp_prox)
                

        
        self.proximity = proximity
        Space.add((self.x,self.y))
        Names.add(name)


class Creatures(Entity):
    def __init__(self, x = 0, y = 0, name = "", proximity = [], life = 1, Food_intake = 0, Speed = 1, Food_Limit = 0):
        self.x = None
        self.y = None
        self.name = None
        self.proximity = None
        self.Food_intake = 0
        self.Speed = 1
        self.Food_Limit = Food_Limit
        super().__init__(x, y, name, proximity,life, Food_intake, Speed)
        self.color = 'White' 
        if self.Food_Limit == 0:
            self.Food_Limit =10
    

    def move(self):
        #code below are movement

        self.life = 1
        Space.discard((self.x,self.y))
        same_move = 0
        temp_movex = self.x + random.choice([-1, 0, 1])
        temp_movey = self.y + random.choice([-1, 0, 1])
        if (temp_movex, temp_movey) in Space:
            same_move += 1
        global generation
#The code below this determines the minimum space a creature can move to  #The code below this determines the maximum space a creature can move to
        Creat_move = 1
        if self.Speed != 0:
            Interval1 = int(100/self.Speed)
        if self.Speed == 100:
            Creat_move = 0
        if self.Speed == 0:
            Creat_move = 1
        if self.Speed < 50 and self.Speed != 0:
            Creat_move = generation%Interval1
        if self.Speed != 100:
            if self.Speed > 49 and generation%(100/(100-self.Speed)) != 0:
                Creat_move = 0 
        if same_move == 0 and ((temp_movex > 0 and temp_movey > 0) and (temp_movex < 101 and temp_movey < 101)) and Creat_move == 0:
            self.x = temp_movex
            self.y = temp_movey
        Space.add((self.x, self.y))

        #Proximity detector
        proximity = {None}
        proximity.clear()
        temp_proxX = 0
        temp_proxY = 0
        while len(proximity) != 8:
             same_prox = 0
             temp_proxX = self.x + random.choice([-1, 0, 1])
             temp_proxY = self.y + random.choice([-1, 0, 1])
             temp_prox = (temp_proxX, temp_proxY)
             if temp_prox in proximity:
                same_prox +=1
             if (self.x, self.y) == temp_prox:
                 same_prox += 1
             if same_prox == 0:
                  proximity.add(temp_prox)
        global Reality
        global World_Entities
        # tells what to do if it bumps with another entitiy
        #eating
        if self.Food_intake < self.Food_Limit:
            for thing1 in proximity:
                if thing1 in Space:
                    for enty in World_Entities:
                        if (enty.x, enty.y) == thing1 and isinstance(enty, Food):
                            World_Entities.remove(enty)
                            Space.discard((enty.x, enty.y))
                            Names.discard(enty.name)
                            self.Food_intake += 1
        if self.Food_intake < 5:
            self.color = "Violet"
        if self.Food_intake > 5:
            self.color = "White"
        if self.Food_intake > 9:
            self.color = "Yellow"
        if generation == 100:
            self.Food_intake -= 1
        #Death by Hunger
        if self.Food_intake == -1:
            World_Entities.remove(self)
            Names.discard(self.name)
            if (self.x, self.y) in Space:
                Space.remove((self.x, self.y))
            print(self.name + " Died")
            World_Entities.append(Food(x= self.x, y= self.y))
            return



        #color
        creature_surface = pygame.Surface((1*7,1*7))
        creature_surface.fill(self.color)
        screen.blit(creature_surface,(self.x*7,self.y*7))

        #Multiplication
        rando = random.randint(1, 500)
        if self.Food_intake > 5 and rando == 1:
            where_mult = random.choice(list(proximity))
            if where_mult not in Space and 0 not in where_mult:
                World_Entities.append(Creatures(x= where_mult[0], y= where_mult[1], Speed= simple_mutator(self.Speed) ))
                self.Food_intake -= 1


        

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


#Starting code for reality

World_Entities = [Creatures(x= 100, y= 40, Speed= 1, Food_intake= 100000), Food(41, 22)]
Reality = 1
generation = 1


#Put module to add in World_Entities here
Maze = [Barrier(x, y) for x, y in Maze_Module.The_maze]
World_Entities.extend(Maze)

bilang = 0
while bilang != 0:
    World_Entities.append(Creatures(Speed= random.randint(1, 100)))
    bilang -= 1

bilang1 = 0
while bilang1 != 0:
    World_Entities.append(Food())
    bilang1 -= 1

Cycle = 0
Amount_pressed = 0
User_mode = 0



#Where the magic happens
while Reality == 1:
    if len(Names) > 9900:
        print("Names is full")
    generation += 1
    # Simple detector if Entities spawn in the same location 
    if Cycle < 1 and generation < 3:
        for the_thing in World_Entities:
            for the_thing2 in World_Entities:
                if the_thing is not the_thing2:
                    if (the_thing.x, the_thing.y) == (the_thing2.x , the_thing2.y):
                        Reality = 0
                        print("Entities exist in the same location")
    for everything in World_Entities[:]:
        if hasattr(everything, "move"):
         everything.move()
    for everything in World_Entities:
        if hasattr(everything, "image"):
            everything.image()

    if generation == 100:
        generation = 0
        Cycle += 1
        print("Cycle: " + str(Cycle))
    
    #Spontaneous food creation
    if generation > 10 and len(World_Entities) < 9900:
        World_Entities.append(Food())
    
    #UserMode
    while User_mode == 1:
        if User_mode == 1:
            user_input = input("Input here: ")
        if user_input.lower() == "resume":
            User_mode = 0
        if user_input.lower() == "list creatures":
            counter1 = 0
            for things_in in World_Entities:
                 if isinstance(things_in, Creatures):
                     print(things_in.name)
                     counter1 += 1
            print("Total Number: " + str(counter1))

#Keyboard commands
    for event in pygame.event.get():
         #Keyboardcommands
         
         if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
             #World_info
             User_mode = 1

    if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()
    screen.fill((0, 0, 0))




   

          



    
