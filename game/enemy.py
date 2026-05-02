import pygame
import math
from config import ENEMY_TYPES, GRID_SIZE, MAP_PATH


class Enemy:
    def __init__(self, enemy_type):
        self.enemy_type = enemy_type
        self.config = ENEMY_TYPES[enemy_type]
        self.health = self.config["health"]
        self.max_health = self.config["health"]
        self.speed = self.config["speed"]
        self.base_speed = self.config["speed"]
        self.reward = self.config["reward"]
        self.color = self.config["color"]
        self.size = self.config["size"]
        
        start_pos = MAP_PATH[0]
        self.x = start_pos[0] * GRID_SIZE + GRID_SIZE // 2
        self.y = start_pos[1] * GRID_SIZE + GRID_SIZE // 2
        
        self.path_index = 0
        self.slow_effect = 0
        self.slow_end_time = 0
        self.reached_end = False
        self.is_dead = False
    
    def update(self, current_time):
        if current_time < self.slow_end_time and self.slow_effect > 0:
            self.speed = self.base_speed * (1 - self.slow_effect)
        else:
            self.speed = self.base_speed
            self.slow_effect = 0
        
        if self.path_index < len(MAP_PATH) - 1:
            target_pos = MAP_PATH[self.path_index + 1]
            target_x = target_pos[0] * GRID_SIZE + GRID_SIZE // 2
            target_y = target_pos[1] * GRID_SIZE + GRID_SIZE // 2
            
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.hypot(dx, dy)
            
            if distance < self.speed:
                self.x = target_x
                self.y = target_y
                self.path_index += 1
            else:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed
        else:
            self.reached_end = True
    
    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.is_dead = True
    
    def apply_slow(self, slow_amount, duration, current_time):
        if slow_amount > self.slow_effect:
            self.slow_effect = slow_amount
            self.slow_end_time = current_time + duration
    
    def get_pos(self):
        return (self.x, self.y)
    
    def get_grid_pos(self):
        return (int(self.x // GRID_SIZE), int(self.y // GRID_SIZE))
    
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size // 2)
        
        health_bar_width = self.size
        health_bar_height = 5
        health_x = self.x - health_bar_width // 2
        health_y = self.y - self.size // 2 - 10
        
        pygame.draw.rect(screen, (255, 0, 0), (health_x, health_y, health_bar_width, health_bar_height))
        
        health_ratio = self.health / self.max_health
        pygame.draw.rect(screen, (0, 255, 0), (health_x, health_y, health_bar_width * health_ratio, health_bar_height))
