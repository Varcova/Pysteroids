import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
		self.a_x = x
		self.a_y = y
		self.a_radius = radius

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")

			split_angle = random.uniform(20,50)
			#unit_a_move = self.velocity.rotate(split_angle)
			#unit_b_move = self.velocity.rotate(split_angle/-1)
			new_radius = self.radius - ASTEROID_MIN_RADIUS

			asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
			asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)

			asteroid_a.velocity = self.velocity.rotate(split_angle) * 1.2
			asteroid_b.velocity = self.velocity.rotate(split_angle/-1) * 1.2



