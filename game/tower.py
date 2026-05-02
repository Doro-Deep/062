import pygame
import math
from config import TOWER_TYPES, GRID_SIZE


class Tower:
    def __init__(self, tower_type, grid_pos):
        self.tower_type = tower_type
        self.config = TOWER_TYPES[tower_type]
        self.grid_pos = grid_pos
        self.x = grid_pos[0] * GRID_SIZE + GRID_SIZE // 2
        self.y = grid_pos[1] * GRID_SIZE + GRID_SIZE // 2
        self.last_shot = 0
        self.target = None
        self.angle = 0
    
    def get_pos(self):
        return (self.x, self.y)
    
    def get_grid_pos(self):
        return self.grid_pos
    
    def update(self, enemies, current_time):
        self.find_target(enemies)
        
        if self.target and current_time - self.last_shot >= self.config["fire_rate"]:
            self.attack(enemies, current_time)
            self.last_shot = current_time
        
        if self.target:
            dx = self.target.x - self.x
            dy = self.target.y - self.y
            self.angle = math.atan2(dy, dx)
    
    def find_target(self, enemies):
        closest = None
        min_distance = float('inf')
        
        for enemy in enemies:
            distance = math.hypot(enemy.x - self.x, enemy.y - self.y)
            if distance <= self.config["range"] and distance < min_distance:
                min_distance = distance
                closest = enemy
        
        self.target = closest
    
    def attack(self, enemies, current_time):
        pass
    
    def draw(self, screen, show_range=False):
        if show_range:
            pygame.draw.circle(screen, (0, 0, 0, 50), (self.x, self.y), self.config["range"], 2)
        
        color = self.config["color"]
        pygame.draw.circle(screen, color, (self.x, self.y), GRID_SIZE // 2 - 5)
        
        self._draw_tower_details(screen)
    
    def _draw_tower_details(self, screen):
        pass


class ChiliTower(Tower):
    def __init__(self, grid_pos):
        super().__init__("chili", grid_pos)
        self.projectiles = []
    
    def attack(self, enemies, current_time):
        if self.target:
            from game.projectile import Projectile
            projectile = Projectile(
                self.x, self.y, 
                self.target, 
                self.config["damage"],
                self.config["projectile_speed"],
                self.config["projectile_color"]
            )
            self.projectiles.append(projectile)
    
    def update_projectiles(self, enemies):
        to_remove = []
        for idx, proj in enumerate(self.projectiles):
            hit = proj.update(enemies)
            if hit:
                to_remove.append(idx)
        
        for idx in reversed(to_remove):
            del self.projectiles[idx]
    
    def _draw_tower_details(self, screen):
        end_x = self.x + math.cos(self.angle) * 15
        end_y = self.y + math.sin(self.angle) * 15
        pygame.draw.line(screen, (100, 0, 0), (self.x, self.y), (end_x, end_y), 8)
    
    def draw_projectiles(self, screen):
        for proj in self.projectiles:
            proj.draw(screen)


class IceCreamTower(Tower):
    def __init__(self, grid_pos):
        super().__init__("ice_cream", grid_pos)
        self.projectiles = []
    
    def attack(self, enemies, current_time):
        if self.target:
            from game.projectile import IceProjectile
            projectile = IceProjectile(
                self.x, self.y, 
                self.target, 
                self.config["damage"],
                self.config["projectile_speed"],
                self.config["projectile_color"],
                self.config["slow_effect"],
                self.config["slow_duration"]
            )
            self.projectiles.append(projectile)
    
    def update_projectiles(self, enemies):
        to_remove = []
        for idx, proj in enumerate(self.projectiles):
            hit = proj.update(enemies)
            if hit:
                to_remove.append(idx)
        
        for idx in reversed(to_remove):
            del self.projectiles[idx]
    
    def _draw_tower_details(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), (self.x, self.y), 12)
        pygame.draw.circle(screen, (200, 200, 255), (self.x, self.y), 8)
    
    def draw_projectiles(self, screen):
        for proj in self.projectiles:
            proj.draw(screen)


class HamburgerTower(Tower):
    def __init__(self, grid_pos):
        super().__init__("hamburger", grid_pos)
        self.projectiles = []
    
    def attack(self, enemies, current_time):
        if self.target:
            from game.projectile import AOEProjectile
            projectile = AOEProjectile(
                self.x, self.y, 
                self.target, 
                self.config["damage"],
                self.config["projectile_speed"],
                self.config["projectile_color"],
                self.config["aoe_radius"]
            )
            self.projectiles.append(projectile)
    
    def update_projectiles(self, enemies):
        to_remove = []
        for idx, proj in enumerate(self.projectiles):
            hit = proj.update(enemies)
            if hit:
                to_remove.append(idx)
        
        for idx in reversed(to_remove):
            del self.projectiles[idx]
    
    def _draw_tower_details(self, screen):
        pygame.draw.rect(screen, (210, 180, 140), (self.x - 15, self.y - 8, 30, 5))
        pygame.draw.rect(screen, (34, 139, 34), (self.x - 12, self.y - 3, 24, 4))
        pygame.draw.rect(screen, (220, 20, 60), (self.x - 10, self.y + 1, 20, 3))
        pygame.draw.rect(screen, (210, 180, 140), (self.x - 15, self.y + 4, 30, 5))
    
    def draw_projectiles(self, screen):
        for proj in self.projectiles:
            proj.draw(screen)
