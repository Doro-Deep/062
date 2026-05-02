import pygame
import sys
from config import *
from game.game_manager import GameManager
from ui.ui_manager import UIManager


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("厨房怪兽塔防战")
    clock = pygame.time.Clock()
    
    game_manager = GameManager()
    ui_manager = UIManager(screen)
    
    running = True
    game_state = "playing"  # playing, won, lost
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and game_state == "playing":
                handle_mouse_click(event, game_manager, ui_manager)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_manager.reset()
                    ui_manager.reset()
                    game_state = "playing"
        
        if game_state == "playing":
            game_manager.update()
            game_state = check_game_state(game_manager)
        
        ui_manager.draw(screen, game_manager, game_state)
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()


def handle_mouse_click(event, game_manager, ui_manager):
    mouse_pos = event.pos
    tower_selected = ui_manager.get_selected_tower()
    
    if tower_selected:
        placed = game_manager.place_tower(tower_selected, mouse_pos)
        if placed:
            ui_manager.reset()
    else:
        tower_clicked = ui_manager.tower_clicked(mouse_pos)
        if tower_clicked:
            ui_manager.select_tower(tower_clicked)


def check_game_state(game_manager):
    if game_manager.lives <= 0:
        return "lost"
    elif game_manager.wave_manager.all_waves_complete() and not game_manager.enemies:
        return "won"
    return "playing"


if __name__ == "__main__":
    main()
