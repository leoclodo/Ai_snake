import sys
import pygame
from pygame.locals import *
import time
import random
import numpy as np

SIZE = 50

class Apple:
    def __init__(self, parent_screen):
        self.parent_screen = parent_screen
        self.block = pygame.image.load("ressources/crousty.png").convert()
        self.block = pygame.transform.scale(self.block, (SIZE,SIZE))
        self.x = random.randint(0, 15)*SIZE
        self.y = random.randint(0, 11)*SIZE
    
    def draw(self):
        self.parent_screen.blit(self.block, (self.x, self.y))

    def move(self):
        self.x = random.randint(0, 15)*SIZE
        self.y = random.randint(0, 11)*SIZE

class Snake:
    def __init__(self, parent_screen, length):
        self.parent_screen = parent_screen
        self.length = length
        self.block = pygame.image.load("ressources/images.png").convert()
        self.block = pygame.transform.scale(self.block, (SIZE,SIZE))
        self.x = [random.randint(0, 14) * SIZE for _ in range(length)]
        self.y = [random.randint(0, 10) * SIZE for _ in range(length)]
        self.direction = "down"
    
    def draw(self):
        self.parent_screen.fill((32, 117, 37))
        for i in range(self.length):
            self.parent_screen.blit(self.block, (self.x[i], self.y[i]))

    def move_left(self):
        self.direction = "left"
    def move_right(self):
        self.direction = "right"
    def move_up(self):
        self.direction = "up"
    def move_down(self):
        self.direction = "down"


    def increase_length(self):
        self.length += 1
        self.x.append(-1)
        self.y.append(-1)

    def walk(self, action):
        for i in range(self.length-1, 0, -1):
            self.x[i] = self.x[i-1]
            self.y[i] = self.y[i-1]
        
        clock_wise = ['right', 'down', 'left', 'up']
        idx = clock_wise.index(self.direction)
        new_direction = 'down'

        if np.array_equal(action, [0, 0, 1]):
            new_direction = clock_wise[(idx-1)%4]

        if np.array_equal(action, [0, 1, 0]):
            pass
        
        if np.array_equal(action, [1, 0, 0]):
            new_direction = clock_wise[(idx+1)%4]

        self.direction = new_direction


        if self.direction == "up":
            self.y[0] -= SIZE
            self.draw()
        if self.direction == "down":
            self.y[0] += SIZE
            self.draw()
        if self.direction == "right":
            self.x[0] += SIZE
            self.draw()
        if self.direction == "left":
            self.x[0] -= SIZE
            self.draw()

class Game:

    def __init__(self):
        pygame.init()
        self.largeur = 800
        self.hauteur = 600
        self.surface = pygame.display.set_mode(size=(self.largeur, self.hauteur))
        self.surface.fill((32, 117, 37))
        self.snake = Snake(self.surface, 1)
        self.snake.draw()
        self.apple = Apple(self.surface)
        self.apple.draw()
        self.score = 0
        self.food = None
        self.frame_iteration = 0
        self.reward = 0
        self.game_over = False
        self.previous_distance = abs(self.apple.x - self.snake.x[0]) + abs(self.apple.y - self.snake.y[0])

    def restart_game(self):
        self.snake = Snake(self.surface, 1)
        self.snake.draw()
        self.apple = Apple(self.surface)
        self.apple.draw()

        self.score = 0
        self.food = None
        self.frame_iteration = 0
        self.previous_distance = abs(self.apple.x - self.snake.x[0]) + abs(self.apple.y - self.snake.y[0])
        done = False
        reward = 0

    def is_colision(self, x1, y1, x2, y2):
        if x1 >= x2 and x1 < x2 + SIZE:
            if y1 >= y2 and y1 < y2 + SIZE:
                return True

    def is_out(self, x1, y1, largeur, hauteur):     
        if x1 < 0 or x1 > largeur - SIZE or y1 < 0 or y1 > hauteur - SIZE:
            return True
        return False
    
    def danger(self, x1, y1, x2, y2):
        for i in range(2, self.snake.length):
            if self.is_colision(x2, y2, self.snake.x[i], self.snake.y[i]):
                return True
        if self.is_out(x2, y2, self.largeur, self.hauteur):
            return True
        return False
    
    def live_or_die(self):
        for i in range(2, self.snake.length):
            if self.is_colision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
               self.restart_game()
               return -10, True

        if self.is_out(self.snake.x[0], self.snake.y[0], self.largeur, self.hauteur) or self.frame_iteration > 100*self.snake.length:
            self.restart_game()
            return -10, True

        return 0, False

    def play(self, action):
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN and event.key == K_ESCAPE:
                pygame.quit()
                sys.exit()

        self.frame_iteration += 1

        prev_distance = self.previous_distance
        self.snake.walk(action)
        self.apple.draw()
        current_distance = abs(self.apple.x - self.snake.x[0]) + abs(self.apple.y - self.snake.y[0])
        reward = (prev_distance - current_distance) / SIZE
        

        if self.is_colision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
            self.snake.increase_length()
            self.apple.move()
            self.score += 1
            reward += 10
            # Recalculate distance after apple moves to new position
            current_distance = abs(self.apple.x - self.snake.x[0]) + abs(self.apple.y - self.snake.y[0])

        score_to_return = self.score
        death_reward, done = self.live_or_die()
        reward += death_reward
        
        self.previous_distance = current_distance

        pygame.display.flip()
        pygame.time.delay(80)
        return reward, done, score_to_return

    def run(self, action):
            
        running = False

        while running == False:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = True
                  #  if event.key == K_UP:
                   #     self.snake.move_up()
                   # if event.key == K_RIGHT:
                   #     self.snake.move_right()
                   # if event.key == K_LEFT:
                    #    self.snake.move_left()
                    #if event.key == K_DOWN:
                     #   self.snake.move_down()
                elif event.type == QUIT:
                    running = True
    
        self.play(action)
        time.sleep(0.3)