import pygame

pygame.init()
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
dt = 0
running = True
player = pygame.Vector2(screen.get_width()/2, screen.get_height()/2)
class circle:
    def __init__(self, player, radius, color):
        self.player = player
        self.radius = radius
        self.color = color
    def draw(self):
        pygame.draw.circle(screen, self.color, self.player, self.radius)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    my_circle = circle(player, 75, (0, 255, 0))
    my_circle.draw()
    if keys[pygame.K_w]:
        player.y -= 500 * dt
    if keys[pygame.K_s]:
        player.y += 500 * dt
    if keys[pygame.K_a]:
        player.x -= 500 * dt
    if keys[pygame.K_d]:
        player.x += 500 * dt
    pygame.display.update()
    dt = clock.tick(60)/1000

pygame.quit()

