import pygame, sys

pygame.init()
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()

player = pygame.Rect(100,100,40,40)
bombs = []

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bombs.append([player.center, 60])

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    for bomb in bombs[:]:
        bomb[1] -= 1

        if bomb[1] <= 0:
            bombs.remove(bomb)

    screen.fill((40,120,60))

    pygame.draw.rect(screen,(50,100,220),player)

    for bomb in bombs:
        pygame.draw.circle(
            screen,(20,20,20),bomb[0],18
        )

    pygame.display.flip()
    clock.tick(60)