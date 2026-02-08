import pygame
import shot
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, LINE_WIDTH

class Player(CircleShape):
	def __init__(self, x, y):
		super().__init__(x, y, PLAYER_RADIUS)
		self.p_x = x
		self.p_y = y
		self.p_radius = PLAYER_RADIUS
		self.rotation = 0
		self.gun_cooldown = 0
		self.col_toggle = 1
		self.color = "white"

	def triangle(self):
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
		a = self.position + forward * self.radius
		b = self.position - forward * self.radius - right
		c = self.position - forward * self.radius + right
		return [a, b, c]

	def rotate(self, dt):
		self.rotation += PLAYER_TURN_SPEED * dt
		return self.rotation

	def draw(self, screen):
			pygame.draw.polygon(screen, self.color, self.triangle(), LINE_WIDTH)

	def move(self, dt):
		unit_vector = pygame.Vector2(0, 1)
		rotated_vector = unit_vector.rotate(self.rotation)
		rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
		self.position += rotated_with_speed_vector

	def shoot(self):
		if self.gun_cooldown > 0:
			return
		else:
			self.gun_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
			bullet = shot.Shot(self.position.x, self.position.y)
			unit_vector = pygame.Vector2(0, 1)
			rotated_vector = unit_vector.rotate(self.rotation)
			rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
			bullet.velocity = rotated_with_speed_vector

	def getCollisionToggle(self):
		return self.col_toggle

	def collisionToggle(self):

		if self.gun_cooldown > 0:
			return
		else:
			self.gun_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS/2			
			if self.col_toggle == 0:
				self.col_toggle = 1
				self.color = "white"
				print("Player collision: ON (white)")
				return	
			if self.col_toggle == 1:
				self.col_toggle = 0
				self.color = "blue"
				print("Player collision: OFF (blue)")
				return

		

	def update(self, dt):
		keys = pygame.key.get_pressed()
		self.gun_cooldown -= dt #reduce cooldown by time passed

		if keys[pygame.K_a]:
			self.rotate(dt/-1)
		if keys[pygame.K_d]:
			self.rotate(dt)
		if keys[pygame.K_w]:
			self.move(dt)
		if keys[pygame.K_s]:
			self.move(dt/-1)
		if keys[pygame.K_SPACE]:
			self.shoot()
		if keys[pygame.K_x]:
			self.collisionToggle()
				