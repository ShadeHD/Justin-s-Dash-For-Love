import pygame
from settings import *

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        self.image = pygame.transform.scale(image, (OBSTACLE_SIZE, OBSTACLE_SIZE))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.original_y = y  # Store original Y position
        
        # Remove background and make it look like a monster
        self.image = self.make_monster_like(self.image)

    def make_monster_like(self, image):
        """Make obstacle look more like a monster"""
        # Create a surface with alpha channel
        surface = pygame.Surface(image.get_size(), pygame.SRCALPHA)
        
        # Get the color of the top-left pixel (assumed to be background)
        bg_color = image.get_at((0, 0))
        
        # Copy pixels, but make background transparent and add monster effects
        for x in range(image.get_width()):
            for y in range(image.get_height()):
                pixel = image.get_at((x, y))
                # If pixel is close to background color, make it transparent
                if abs(pixel[0] - bg_color[0]) < 30 and abs(pixel[1] - bg_color[1]) < 30 and abs(pixel[2] - bg_color[2]) < 30:
                    surface.set_at((x, y), (0, 0, 0, 0))  # Transparent
                else:
                    # Add some monster-like color effects
                    r, g, b = pixel[0], pixel[1], pixel[2]
                    # Make it slightly darker and more menacing
                    r = max(0, r - 20)
                    g = max(0, g - 30)
                    b = max(0, b - 10)
                    surface.set_at((x, y), (r, g, b, pixel[3]))
        
        return surface

    def update(self, dt):
        # Obstacles are STATIC - they don't move
        # The player moves forward past them
        pass

    def draw(self, screen):
        screen.blit(self.image, self.rect)


