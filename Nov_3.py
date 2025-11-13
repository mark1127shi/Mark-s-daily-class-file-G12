import pygame

pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
dt = 0
player = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
running = True



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill('pink')
    pygame.draw.circle(screen, 'red', player, 50)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player.y -= 500 * dt
    if keys[pygame.K_s]:
        player.y += 500 * dt
    if keys[pygame.K_a]:
        player.x -= 500 * dt
    if keys[pygame.K_d]:
        player.x += 500 * dt
    pygame.display.update()

    #to make it not go out the screen
    if player[0] > 1230:
        player.x -= 500 * dt
    if player[0] < 50:
        player.x += 500 * dt
    if player[1] > 670:
        player.y -= 500 * dt
    if player[1] < 50:
        player.y += 500 * dt

    dt = clock.tick(60)/1000.0 #to make it more smooth



pygame.quit()