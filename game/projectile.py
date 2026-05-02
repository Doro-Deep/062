import pygame
import math


class Projectile:
    def __init__(self, x, y, target, damage, speed, color):
        self.x = x
        self.y = y
        self.target = target
        self.damage = damage
        self.speed = speed
        self.color = color
        self.radius = 6
    
    def update(self, enemies):
        if not self.target or self.target.is_dead:
            return True
        
        dx = self.target.x - self.x
        dy = self.target.y - self.y
        distance = math.hypot(dx, dy)
        
        if distance < self.speed:
            self._on_hit(enemies)
            return True
        
        self.x += (dx / distance) * self.speed
        self.y += (dy / distance) * self.speed
        
        return False
    
    def _on_hit(self, enemies):
        if self.target:
            self.target.take_damage(self.damage)
    
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)


class IceProjectile(Projectile):
    def __init__(self, x, y, target, damage, speed, color, slow_effect, slow_duration):
        super().__init__(x, y, target, damage, speed, color)
        self.slow_effect = slow_effect
        self.slow_duration = slow_duration
    
    def _on_hit(self, enemies):
        if self.target:
            self.target.take_damage(self.damage)
            import pygame
            self.target.apply_slow(self.slow_effect, self.slow_duration, pygame.time.get_ticks())


class AOEProjectile(Projectile):
    def __init__(self, x, y, target, damage, speed, color, aoe_radius):
        super().__init__(x, y, target, damage, speed, color)
        self.aoe_radius = aoe_radius
        self.radius = 10
    
    def _on_hit(self, enemies):
        for enemy in enemies:
            if not enemy.is_dead:
                distance = math.hypot(enemy.x - self.x, enemy.y - self.y)
                if distance <= self.aoe_radius:
                    enemy.take_damage(self.damage)
