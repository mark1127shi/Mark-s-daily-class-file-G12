import pygame

pygame.init() #initialization
#set the gaming window
screen = pygame.display.set_mode((800, 600)) #set the width and height
pygame.display.set_caption("Move the Square") #name of the window
#RGB
BLUE = (0,0,255)
#create the square
player = pygame.Rect(50, 50, 50, 50) # in the round brackets (left, top, width, height)
speed_x = 8
speed_y = 5
clock = pygame.time.Clock()

#game main loop
running = True
background = pygame.image.load('background.jpg')
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #keyboard control
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= speed_x
    if keys[pygame.K_RIGHT]:
        player.x += speed_x
    if keys[pygame.K_UP]:
        player.y -= speed_y
    if keys[pygame.K_DOWN]:
        player.y += speed_y
    # Keep the square inside the screen
    player.clamp_ip(screen.get_rect())
    # Draw background first(Both two line give a method to build a background)
    #screen.fill(BLUE)
    screen.blit(background, (0, 0))
    # Draw the square
    pygame.draw.rect(screen,BLUE,player)
    # Update display
    pygame.display.update()
    clock.tick(60)
pygame.quit()

