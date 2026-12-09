import pygame, random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
	def __init__(self, x: float, y: float, radius: float) -> None:
		super().__init__(x, y, radius)
		self.x = x
		self.y = y

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		asteroid_speed = self.velocity * dt
		self.position = self.position + asteroid_speed

	def split(self):
		self.kill()
		if self.radius == ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		degree = random.uniform(20,50)
		first_asteroid_velocity = self.velocity.rotate(degree)
		second_asteroid_velocity = self.velocity.rotate(-degree)
		new_radius = self.radius - ASTEROID_MIN_RADIUS
		first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
		second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
		first_asteroid.velocity = first_asteroid_velocity * 1.2
		second_asteroid.velocity = second_asteroid_velocity * 1.2
