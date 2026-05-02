import pygame
from config import STARTING_GOLD, STARTING_LIVES, TOWER_TYPES, GRID_SIZE, TOWER_SPOTS
from game.tower import ChiliTower, IceCreamTower, HamburgerTower
from game.wave_manager import WaveManager


class GameManager:
    def __init__(self):
        self.gold = STARTING_GOLD
        self.lives = STARTING_LIVES
        self.towers = []
        self.enemies = []
        self.wave_manager = WaveManager()
        self.occupied_spots = set()
        self.current_time = 0
        self._init_wave()
    
    def _init_wave(self):
        if self.wave_manager.get_current_wave() == 0:
            self.wave_manager.start_wave(1)
    
    def update(self):
        self.current_time = pygame.time.get_ticks()
        
        new_enemies = self.wave_manager.update(self.current_time)
        self.enemies.extend(new_enemies)
        
        for tower in self.towers:
            tower.update(self.enemies, self.current_time)
            if hasattr(tower, 'update_projectiles'):
                tower.update_projectiles(self.enemies)
        
        enemies_to_remove = []
        for idx, enemy in enumerate(self.enemies):
            enemy.update(self.current_time)
            
            if enemy.is_dead:
                self.gold += enemy.reward
                enemies_to_remove.append(idx)
            elif enemy.reached_end:
                self.lives -= 1
                enemies_to_remove.append(idx)
        
        for idx in reversed(enemies_to_remove):
            del self.enemies[idx]
        
        if self.wave_manager.is_wave_complete and not self.enemies:
            if not self.wave_manager.all_waves_complete():
                self.wave_manager.start_wave(self.wave_manager.get_current_wave() + 1)
    
    def place_tower(self, tower_type, mouse_pos):
        if tower_type not in TOWER_TYPES:
            return False
        
        cost = TOWER_TYPES[tower_type]["cost"]
        if self.gold < cost:
            return False
        
        grid_x = mouse_pos[0] // GRID_SIZE
        grid_y = mouse_pos[1] // GRID_SIZE
        grid_pos = (grid_x, grid_y)
        
        if grid_pos not in TOWER_SPOTS:
            return False
        
        if grid_pos in self.occupied_spots:
            return False
        
        if tower_type == "chili":
            tower = ChiliTower(grid_pos)
        elif tower_type == "ice_cream":
            tower = IceCreamTower(grid_pos)
        elif tower_type == "hamburger":
            tower = HamburgerTower(grid_pos)
        else:
            return False
        
        self.towers.append(tower)
        self.occupied_spots.add(grid_pos)
        self.gold -= cost
        
        return True
    
    def can_place_tower(self, grid_pos):
        return grid_pos in TOWER_SPOTS and grid_pos not in self.occupied_spots
    
    def get_tower_at(self, grid_pos):
        for tower in self.towers:
            if tower.get_grid_pos() == grid_pos:
                return tower
        return None
    
    def reset(self):
        self.gold = STARTING_GOLD
        self.lives = STARTING_LIVES
        self.towers = []
        self.enemies = []
        self.wave_manager = WaveManager()
        self.occupied_spots = set()
        self._init_wave()
