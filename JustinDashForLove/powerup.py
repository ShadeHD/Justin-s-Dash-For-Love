import pygame
from settings import *

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, image, x, y, powerup_type, duration):
        super().__init__()
        self.image = pygame.transform.scale(image, (POWERUP_SIZE, POWERUP_SIZE))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.powerup_type = powerup_type
        self.duration = duration
        self.original_y = y  # Store original Y position
        
        # Create kiss emoji for coin powerups
        if powerup_type == "coin":
            self.image = self.create_kiss_emoji()

    def create_kiss_emoji(self):
        """Create a kiss emoji surface"""
        surface = pygame.Surface((POWERUP_SIZE, POWERUP_SIZE), pygame.SRCALPHA)
        
        # Draw kiss emoji (simplified)
        # Background circle
        pygame.draw.circle(surface, (255, 255, 0), (POWERUP_SIZE//2, POWERUP_SIZE//2), POWERUP_SIZE//2)
        pygame.draw.circle(surface, (255, 200, 0), (POWERUP_SIZE//2, POWERUP_SIZE//2), POWERUP_SIZE//2 - 2)
        
        # Eyes
        pygame.draw.circle(surface, (0, 0, 0), (POWERUP_SIZE//2 - 8, POWERUP_SIZE//2 - 5), 2)
        pygame.draw.circle(surface, (0, 0, 0), (POWERUP_SIZE//2 + 8, POWERUP_SIZE//2 - 5), 2)
        
        # Kiss mouth (simplified)
        pygame.draw.circle(surface, (255, 100, 100), (POWERUP_SIZE//2, POWERUP_SIZE//2 + 8), 4)
        
        return surface

    def update(self, dt):
        # Powerups are STATIC - they don't move
        # The player moves forward past them
        pass

    def apply_effect(self, player):
        if self.powerup_type == "coin":
            player.collect_coin()
        elif self.powerup_type == "shield":
            player.activate_shield(self.duration)
        elif self.powerup_type == "magnet":
            player.activate_magnet(self.duration)
        elif self.powerup_type == "speed_boost":
            player.activate_speed_boost(self.duration)

    def draw(self, screen):
        screen.blit(self.image, self.rect)


