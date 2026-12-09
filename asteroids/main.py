import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from circleshape import CircleShape
from shot import Shot
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
	clock = pygame.time.Clock()
	dt = 0.0
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	Shot.containers = (shots, updatable, drawable)

	asteroidfield = AsteroidField()
	player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))

	while True:
		log_state()
		for event in pygame.event.get():
			pass
			if event.type == pygame.QUIT:
				return
		dt =  clock.tick(60)/1000
		screen.fill("black")
		for draws in drawable:
			draws.draw(screen)
		for asteroid in asteroids:
			for shot in shots:
				asteroid_shot = shot.collides_with(asteroid)
				if asteroid_shot == True:
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()
		updatable.update(dt)
		for objects in asteroids:
			hit = objects.collides_with(player)
			if hit == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()
		pygame.display.flip()

if __name__ == "__main__":
    main()
