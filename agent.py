import torch
import random
import numpy as np
from collections import deque, namedtuple
from game import Game, SIZE
from model import Linear_Qnet, qtrainer
from helper import plot

MAX_MEMORY = 100_000
BATCH_SIZE = 100
LR = 0.001

Point = namedtuple('Point', 'x,y')

class Agent:
   def __init__(self):
      self.n_games = 0
      self.epsilon = 0
      self.gamma = 0.9
      self.memory = deque(maxlen=MAX_MEMORY)
      self.model = Linear_Qnet(11, 256, 3)
      self.trainer = qtrainer(self.model, gamma = self.gamma, lr = LR)

   def get_state(self, game):
      head = Point(game.snake.x[0], game.snake.y[0])

      point_r = Point(head.x + SIZE, head.y)
      point_d = Point(head.x, head.y + SIZE)
      point_l = Point(head.x - SIZE, head.y)
      point_u = Point(head.x, head.y - SIZE)

      dir_r = game.snake.direction == "right"
      dir_d = game.snake.direction == "down"
      dir_l = game.snake.direction == "left"
      dir_u = game.snake.direction == "up"

      state = [
         (dir_r and (game.danger(head.x, head.y, point_u.x, point_u.y))) or
         (dir_d and (game.danger(head.x, head.y, point_r.x, point_r.y))) or
         (dir_l and (game.danger(head.x, head.y, point_d.x, point_d.y))) or
         (dir_u and (game.danger(head.x, head.y, point_l.x, point_l.y))),

         (dir_u and (game.danger(head.x, head.y, point_u.x, point_u.y))) or
         (dir_r and (game.danger(head.x, head.y, point_r.x, point_r.y))) or
         (dir_d and (game.danger(head.x, head.y, point_d.x, point_d.y))) or
         (dir_l and (game.danger(head.x, head.y, point_l.x, point_l.y))),

         (dir_l and (game.danger(head.x, head.y, point_u.x, point_u.y))) or
         (dir_u and (game.danger(head.x, head.y, point_r.x, point_r.y))) or
         (dir_r and (game.danger(head.x, head.y, point_d.x, point_d.y))) or
         (dir_d and (game.danger(head.x, head.y, point_l.x, point_l.y))),

         dir_r,
         dir_d,
         dir_l,
         dir_u,

         game.apple.x > head.x,
         game.apple.y > head.y,
         game.apple.x < head.x,
         game.apple.y < head.y
      ]
      
      

      return np.array(state, dtype=int)

   def remember(self, state, action, reward, next_state, done):
      self.memory.append((state, action, reward, next_state, done))

   def train_short_memory(self, state, action, reward, next_state, done):
      self.trainer.train_step(state, action, reward, next_state, done)
      

   def train_long_memory(self):
      if len(self.memory) > BATCH_SIZE:
         mini_memory = random.sample(self.memory, BATCH_SIZE)
      else:
         mini_memory = self.memory
      
      states, actions, rewards, next_states, dones = zip(*mini_memory)
      self.trainer.train_step(states, actions, rewards, next_states, dones)

   def get_action(self, state):
      self.epsilon = 80 - self.n_games
      final_move = [0, 0, 0]
      if random.randint(0, 200) < self.epsilon:
         move = random.randint(0, 2)
         final_move[move] = 1
      else :
         state0 = torch.tensor(state, dtype=torch.float)
         prediction =  self.model(state0)
         move = torch.argmax(prediction).item()
         final_move[move] = 1
      
      return final_move


def train():
   plot_scores = []
   mean_plot_squors = []
   total_scores = 0
   record = 0
   agent = Agent()
   game = Game()

   episode_reward = 0
   while True :
      #get old state
      old_state = agent.get_state(game)
      #moove
      action  = agent.get_action(old_state)
      #result
      reward, done, score = game.play(action)
      episode_reward += reward
   

      state_new  = agent.get_state(game)
      #train short memory
      agent.train_short_memory(old_state, action, reward, state_new, done)
      #remember
      agent.remember(old_state, action, reward, state_new, done)

      if done:
         #train long memory
         total_scores += score
         agent.n_games += 1
         agent.train_long_memory()
         print(agent.n_games, score, episode_reward, agent.epsilon)
         episode_reward = 0
      

         if score > record:
            record = score
            agent.model.save()

         plot_scores.append(score)
         mean_score = total_scores / agent.n_games
         mean_plot_squors.append(mean_score)
         plot(plot_scores, mean_plot_squors)


if __name__ == '__main__' :
   train()