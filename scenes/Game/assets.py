import pygame
import src.constants as constants
import util.sceneManager as sceneManager
import src.display as display

BACK_PANEL_SIZE = min(constants.BASE_SCREEN_SIZE) * 0.75 # 600

def back_panel() -> pygame.Surface:

    surface_size = BACK_PANEL_SIZE * display.Display.Zoom
    surface = pygame.Surface((surface_size, surface_size))
    surface.fill(sceneManager.SceneManager.LoadedScene.PALETTE["back_panel"])
    
    return surface
    
    