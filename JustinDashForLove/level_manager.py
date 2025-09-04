import pygame
import random
from settings import *
from obstacle import Obstacle
from powerup import PowerUp

class LevelManager:
    def __init__(self, asset_loader):
        self.asset_loader = asset_loader
        self.obstacles = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()
        self.last_obstacle_spawn_time = pygame.time.get_ticks()
        self.last_powerup_spawn_time = pygame.time.get_ticks()
        self.obstacle_spawn_interval = OBSTACLE_SPAWN_INTERVAL
        self.game_start_time = pygame.time.get_ticks()
        self.distance = 0
        self.player_forward_speed = PLAYER_FORWARD_SPEED
        self.current_level = 1
        self.level_completed = False

    def update(self, dt):
        self.spawn_obstacles()
        self.spawn_powerups()
        
        # Update distance based on player's forward movement
        self.distance += self.player_forward_speed * dt / 100  # Convert to meters
        
        # Remove obstacles that are far behind the player
        for obstacle in self.obstacles:
            if obstacle.rect.y > SCREEN_HEIGHT + 100:
                obstacle.kill()
                
        # Remove powerups that are far behind the player
        for powerup in self.powerups:
            if powerup.rect.y > SCREEN_HEIGHT + 100:
                powerup.kill()

    def draw(self, screen):
        self.obstacles.draw(screen)
        self.powerups.draw(screen)

    def spawn_obstacles(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_obstacle_spawn_time > self.obstacle_spawn_interval:
            # Choose obstacle type based on level
            if self.current_level == 1:
                obstacle_type = random.choice(["park_bench", "trash_can"])
            else:  # Level 2
                obstacle_type = random.choice(["industrial_crate", "pipe"])
            
            image = self.asset_loader.get_image(obstacle_type)
            
            # Choose a random lane for the obstacle
            lane_index = random.randint(0, len(LANE_POSITIONS) - 1)
            lane_x = LANE_POSITIONS[lane_index]
            y = -OBSTACLE_SIZE  # Spawn off-screen above
            
            obstacle = Obstacle(image, lane_x - OBSTACLE_SIZE // 2, y)
            self.obstacles.add(obstacle)
            self.last_obstacle_spawn_time = current_time

    def spawn_powerups(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_powerup_spawn_time > POWERUP_SPAWN_INTERVAL:
            powerup_type = random.choice(["coin", "magnet", "shield", "speed_boost"])
            image = self.asset_loader.get_image(powerup_type)
            
            # Choose a random lane for the power-up
            lane_index = random.randint(0, len(LANE_POSITIONS) - 1)
            lane_x = LANE_POSITIONS[lane_index]
            y = random.randint(-100, -50)  # Spawn off-screen above
            
            powerup = PowerUp(image, lane_x - POWERUP_SIZE // 2, y, powerup_type, POWERUP_DURATION)
            self.powerups.add(powerup)
            self.last_powerup_spawn_time = current_time

    def check_level_completion(self):
        """Check if current level is completed"""
        if self.current_level == 1 and self.distance >= LEVEL1_DISTANCE:
            return True
        elif self.current_level == 2 and self.distance >= LEVEL2_DISTANCE:
            return True
        return False

    def check_game_completion(self):
        # Check if player has completed both levels
        return self.current_level == 2 and self.distance >= LEVEL2_DISTANCE

    def check_game_timeout(self):
        # Check if 2 minutes have passed
        current_time = pygame.time.get_ticks()
        return (current_time - self.game_start_time) / 1000 >= GAME_DURATION

    def get_remaining_time(self):
        current_time = pygame.time.get_ticks()
        elapsed = (current_time - self.game_start_time) / 1000
        return max(0, GAME_DURATION - elapsed)

    def get_progress_percentage(self):
        if self.current_level == 1:
            return min(100, (self.distance / LEVEL1_DISTANCE) * 100)
        else:
            return min(100, ((self.distance - LEVEL1_DISTANCE) / (LEVEL2_DISTANCE - LEVEL1_DISTANCE)) * 100)

    def get_target_distance(self):
        if self.current_level == 1:
            return LEVEL1_DISTANCE
        else:
            return LEVEL2_DISTANCE

    def start_level_2(self):
        """Start level 2"""
        self.current_level = 2
        self.level_completed = False
        self.distance = 0  # Reset distance for level 2
        self.obstacles.empty()
        self.powerups.empty()

    def reset(self):
        self.obstacles.empty()
        self.powerups.empty()
        self.last_obstacle_spawn_time = pygame.time.get_ticks()
        self.last_powerup_spawn_time = pygame.time.get_ticks()
        self.obstacle_spawn_interval = OBSTACLE_SPAWN_INTERVAL
        self.game_start_time = pygame.time.get_ticks()
        self.distance = 0
        self.current_level = 1
        self.level_completed = False

