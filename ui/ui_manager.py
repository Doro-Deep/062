import pygame
import sys
import os
from config import *


class UIManager:
    def __init__(self, screen):
        self.screen = screen
        self.selected_tower = None
        self.font = None
        self.big_font = None
        self.small_font = None
        self.tower_buttons = self._create_tower_buttons()
        self._init_fonts()
    
    def _create_tower_buttons(self):
        buttons = []
        button_width = 120
        button_height = 60
        spacing = 20
        start_x = SCREEN_WIDTH - (button_width + spacing) * 3
        y = 20
        
        for idx, (tower_type, config) in enumerate(TOWER_TYPES.items()):
            x = start_x + idx * (button_width + spacing)
            button_rect = pygame.Rect(x, y, button_width, button_height)
            buttons.append({
                "type": tower_type,
                "rect": button_rect,
                "config": config
            })
        
        return buttons
    
    def _get_chinese_font(self):
        font_candidates = [
            ("simhei", None),
            ("simsun", None),
            ("msyh", None),
            ("simkai", None),
            ("simfang", None),
            ("microsoft yahei", None),
            ("arial unicode ms", None),
        ]
        
        if sys.platform == "win32":
            windir = os.environ.get("WINDIR", "C:\\Windows")
            font_paths = [
                os.path.join(windir, "Fonts", "simhei.ttf"),
                os.path.join(windir, "Fonts", "simsun.ttc"),
                os.path.join(windir, "Fonts", "msyh.ttc"),
                os.path.join(windir, "Fonts", "simkai.ttf"),
                os.path.join(windir, "Fonts", "simfang.ttf"),
            ]
            for font_path in font_paths:
                if os.path.exists(font_path):
                    font_candidates.insert(0, (None, font_path))
        
        for font_name, font_path in font_candidates:
            try:
                if font_path:
                    font = pygame.font.Font(font_path, 24)
                    test = font.render("测试", True, (0, 0, 0))
                    return font_path
                else:
                    font = pygame.font.SysFont(font_name, 24)
                    if font:
                        test = font.render("测试", True, (0, 0, 0))
                        return font_name
            except:
                continue
        
        return None
    
    def _init_fonts(self):
        try:
            pygame.font.init()
            
            font_source = self._get_chinese_font()
            
            if font_source:
                try:
                    if os.path.exists(str(font_source)):
                        self.font = pygame.font.Font(font_source, 24)
                        self.big_font = pygame.font.Font(font_source, 60)
                        self.small_font = pygame.font.Font(font_source, 36)
                    else:
                        self.font = pygame.font.SysFont(font_source, 24)
                        self.big_font = pygame.font.SysFont(font_source, 60)
                        self.small_font = pygame.font.SysFont(font_source, 36)
                except Exception as e:
                    print(f"字体加载失败: {e}")
                    self.font = pygame.font.Font(None, 24)
                    self.big_font = pygame.font.Font(None, 60)
                    self.small_font = pygame.font.Font(None, 36)
            else:
                self.font = pygame.font.Font(None, 24)
                self.big_font = pygame.font.Font(None, 60)
                self.small_font = pygame.font.Font(None, 36)
                
        except Exception as e:
            print(f"字体初始化警告: {e}")
            self.font = None
            self.big_font = None
            self.small_font = None
    
    def _safe_render(self, font, text, color):
        if font is None:
            return None
        try:
            return font.render(str(text), True, color)
        except Exception as e:
            print(f"文本渲染失败: {e}")
            return None
    
    def reset(self):
        self.selected_tower = None
    
    def get_selected_tower(self):
        return self.selected_tower
    
    def select_tower(self, tower_type):
        if self.selected_tower == tower_type:
            self.selected_tower = None
        else:
            self.selected_tower = tower_type
    
    def tower_clicked(self, mouse_pos):
        for button in self.tower_buttons:
            if button["rect"].collidepoint(mouse_pos):
                return button["type"]
        return None
    
    def draw(self, screen, game_manager, game_state):
        screen.fill(KITCHEN_COLOR)
        
        self._draw_map(screen, game_manager)
        self._draw_towers(screen, game_manager)
        self._draw_enemies(screen, game_manager)
        self._draw_projectiles(screen, game_manager)
        self._draw_tower_buttons(screen, game_manager)
        self._draw_hud(screen, game_manager)
        
        if game_state == "won":
            self._draw_game_over(screen, "你赢了！", GREEN)
        elif game_state == "lost":
            self._draw_game_over(screen, "游戏结束！", RED)
    
    def _draw_map(self, screen, game_manager):
        for grid_pos in MAP_PATH:
            x = grid_pos[0] * GRID_SIZE
            y = grid_pos[1] * GRID_SIZE
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, PATH_COLOR, rect)
            pygame.draw.rect(screen, GRAY, rect, 2)
        
        for grid_pos in TOWER_SPOTS:
            x = grid_pos[0] * GRID_SIZE
            y = grid_pos[1] * GRID_SIZE
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            
            if grid_pos not in game_manager.occupied_spots:
                pygame.draw.rect(screen, LIGHT_GRAY, rect)
                pygame.draw.rect(screen, GRAY, rect, 2)
                
                if self.selected_tower:
                    cost = TOWER_TYPES[self.selected_tower]["cost"]
                    if game_manager.gold >= cost:
                        pygame.draw.rect(screen, (150, 255, 150), rect)
                    pygame.draw.rect(screen, GREEN, rect, 3)
    
    def _draw_towers(self, screen, game_manager):
        for tower in game_manager.towers:
            tower.draw(screen, show_range=False)
    
    def _draw_enemies(self, screen, game_manager):
        for enemy in game_manager.enemies:
            enemy.draw(screen)
    
    def _draw_projectiles(self, screen, game_manager):
        for tower in game_manager.towers:
            if hasattr(tower, 'draw_projectiles'):
                tower.draw_projectiles(screen)
    
    def _draw_tower_buttons(self, screen, game_manager):
        for button in self.tower_buttons:
            rect = button["rect"]
            config = button["config"]
            tower_type = button["type"]
            
            color = config["color"]
            if game_manager.gold < config["cost"]:
                color = GRAY
            
            if self.selected_tower == tower_type:
                pygame.draw.rect(screen, YELLOW, rect.inflate(4, 4))
            
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)
            
            name_surface = self._safe_render(self.font, config["name"], BLACK)
            cost_surface = self._safe_render(self.font, f"${config['cost']}", BLACK)
            
            if name_surface:
                screen.blit(name_surface, (rect.x + 5, rect.y + 5))
            if cost_surface:
                screen.blit(cost_surface, (rect.x + 5, rect.y + 35))
    
    def _draw_hud(self, screen, game_manager):
        gold_text = f"金币: {game_manager.gold}"
        lives_text = f"生命: {game_manager.lives}"
        wave_text = f"波次: {game_manager.wave_manager.get_current_wave()}/{game_manager.wave_manager.get_total_waves()}"
        
        gold_surface = self._safe_render(self.font, gold_text, BLACK)
        lives_surface = self._safe_render(self.font, lives_text, BLACK)
        wave_surface = self._safe_render(self.font, wave_text, BLACK)
        
        if gold_surface:
            screen.blit(gold_surface, (20, SCREEN_HEIGHT - 50))
        if lives_surface:
            screen.blit(lives_surface, (150, SCREEN_HEIGHT - 50))
        if wave_surface:
            screen.blit(wave_surface, (280, SCREEN_HEIGHT - 50))
    
    def _draw_game_over(self, screen, message, color):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        
        text_surface = self._safe_render(self.big_font, message, color)
        restart_surface = self._safe_render(self.small_font, "按 R 重新开始", WHITE)
        
        if text_surface:
            text_x = (SCREEN_WIDTH - text_surface.get_width()) // 2
            text_y = (SCREEN_HEIGHT - text_surface.get_height()) // 2 - 30
            screen.blit(text_surface, (text_x, text_y))
        
        if restart_surface:
            restart_x = (SCREEN_WIDTH - restart_surface.get_width()) // 2
            restart_y = SCREEN_HEIGHT // 2 + 20
            screen.blit(restart_surface, (restart_x, restart_y))
