import pygame
import sys
import settings as sett

# Класс гри
class Game:
    # Метод, що ініціалізує клас і дозволяє розмістити змінні та іншу інфу
    def __init__(self):
        # Ініціалізація фреймворку pygame
        pygame.init()
        # Заголовок вікна
        pygame.display.set_caption("Заголовок вікна")
        # Змінна екрану з його налашуваннями
        self.screen = pygame.display.set_mode(
            (sett.WIDTH, sett.HEIGHT))