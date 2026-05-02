import pygame
from config import WAVE_CONFIG
from game.enemy import Enemy


class WaveManager:
    def __init__(self):
        self.current_wave = 0
        self.wave_start_time = 0
        self.is_wave_active = False
        self.is_wave_complete = False
        self.spawned_enemies = []
        self.enemy_spawn_index = 0
        self.current_wave_config = None
        self.enemy_groups = []
        self.current_group_index = 0
        self.group_spawn_count = 0
        self.last_spawn_time = 0
    
    def start_wave(self, wave_number):
        if wave_number > len(WAVE_CONFIG):
            self.is_wave_active = False
            return []
        
        self.current_wave = wave_number
        self.current_wave_config = WAVE_CONFIG[wave_number - 1]
        self.wave_start_time = pygame.time.get_ticks()
        self.is_wave_active = True
        self.is_wave_complete = False
        self.enemy_groups = self.current_wave_config["enemies"].copy()
        self.current_group_index = 0
        self.group_spawn_count = 0
        self.last_spawn_time = self.wave_start_time
        
        return []
    
    def update(self, current_time):
        new_enemies = []
        
        if not self.is_wave_active:
            return new_enemies
        
        if current_time < self.wave_start_time + self.current_wave_config["start_delay"]:
            return new_enemies
        
        if self.current_group_index < len(self.enemy_groups):
            current_group = self.enemy_groups[self.current_group_index]
            
            if self.group_spawn_count < current_group["count"]:
                if current_time - self.last_spawn_time >= current_group["interval"]:
                    enemy = Enemy(current_group["type"])
                    new_enemies.append(enemy)
                    self.group_spawn_count += 1
                    self.last_spawn_time = current_time
            
            if self.group_spawn_count >= current_group["count"]:
                self.current_group_index += 1
                self.group_spawn_count = 0
        
        if self.current_group_index >= len(self.enemy_groups):
            self.is_wave_complete = True
        
        return new_enemies
    
    def all_waves_complete(self):
        return self.current_wave >= len(WAVE_CONFIG) and self.is_wave_complete
    
    def get_current_wave(self):
        return self.current_wave
    
    def get_total_waves(self):
        return len(WAVE_CONFIG)
