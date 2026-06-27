import pygame
pygame.init()

screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("My First Game Screen")

BACKGROUND_COLOR = (173, 216, 230)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
            
    screen.fill(BACKGROUND_COLOR)
    pygame.display.flip()
pygame.quit()