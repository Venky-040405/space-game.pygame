import random
import pygame
import os

pygame.init()

height = 800
width = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("venkat game")

font = pygame.font.SysFont(None, 32)
fonts = pygame.font.SysFont(None, 50)

#spaceship setting
x = 250
y = 720
speed = 20
current_dir = os.path.dirname(r"C:\Users\VENKATESH\Downloads\arcade-game3.png")
image_path = os.path.join(current_dir, "arcade-game3.png")
image = pygame.image.load(image_path)

#enemies setting1
x1 = random.randint(0, 530)
y1 = 0
speed1 = 0.1
current_dir1 = os.path.dirname(r"C:\Users\VENKATESH\Downloads\skull.png")
image_path1 = os.path.join(current_dir1, "skull.png")
image1 = pygame.image.load(image_path1)

#enemies setting2
x3 = random.randint(0, 530)
y3 = 0
speed3 = 0.1
current_dir3 = os.path.dirname(r"C:\Users\VENKATESH\Downloads\skull (1).png")
image_path3 = os.path.join(current_dir3, "skull (1).png")
image3 = pygame.image.load(image_path3)

#enemies setting3
x4 = random.randint(0, 530)
y4 = 0
speed4 = 0.1
current_dir4 = os.path.dirname(r"C:\Users\VENKATESH\Downloads\skull2.png")
image_path4 = os.path.join(current_dir4, "skull2.png")
image4 = pygame.image.load(image_path4)

# bullets setting
x2 = 250
y2 = 720
speed2 = 5
current_dir2 = os.path.dirname(r"C:\Users\VENKATESH\Downloads\bullet.png")
image_path2 = os.path.join(current_dir2, "bullet.png")
image2 = pygame.image.load(image_path2)

#background image
current = os.path.dirname(r"C:\Users\VENKATESH\Downloads\wepik-export-20240330194904y1pt.jpeg")
imagebg = os.path.join(current, "wepik-export-20240330194904y1pt.jpeg")
bg = pygame.image.load(imagebg)

score = 0

run = True
while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and x > 0:
                x = x - speed
            if event.key == pygame.K_RIGHT and x < 530:
                x = x + speed

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP and y > 0:
                y = y - speed
            if event.key == pygame.K_DOWN and y < 720:
                y = y + speed


    if event.type == pygame.K_TAB:
        if event.key == pygame.K_TAB and y2 < 720:
            y2 = y2 - speed2
    y2 = y2 - speed2
# this is  game over enemies setting
    #enemies 1
    if y1 < 720:
        y1 = y1 + speed1
    elif y1 > 720:
        pygame.quit()

    #enemies 2
    if y3 < 720:
        y3 = y3 + speed3
    elif y3 > 720:
        pygame.quit()

    #enemies 3
    if y4 < 720:
        y4 = y4 + speed4
    elif y4 > 720:
        pygame.quit()


    screen.fill((0, 0, 0))
    screen.blit(bg, (0, 0))
    img1 = screen.blit(image1, (x1, y1))#enemies 1
    img = screen.blit(image, (x, y)) #spaceship
    img2 = screen.blit(image2, (x2, y2))#bullets 1
    img3 = screen.blit(image3, (x3, y3))#enemies 2
    img4 = screen.blit(image4, (x4, y4))#enemies 3

    #the bullects collict with enemies this win spaceship
    if img2.colliderect(img1) and x1 < 530 and y1 < 720:
        x1 = random.randint(1, 530)
        y1 = 0
        x2 = x
        y2 = y
        score = score + 1

    if img2.colliderect(img3) and x3 < 530 and y3 < 720:
        x3 = random.randint(1, 530)
        y3 = 0
        x2 = x
        y2 = y
        score = score + 1
    if img2.colliderect(img4) and x4 < 530 and y4 < 720:
        x4 = random.randint(1, 530)
        y4 = 0
        x2 = x
        y2 = y
        score = score + 1

    #touch to the end and reset the bullet
    if y2 == 0:
        x2 = x
        y2 = y


#this is enemies win and life decrease
    if img1.colliderect(img):
        gameover()
        pygame.quit()
    elif img3.colliderect(img):
        gameover()
        pygame.quit()
    elif img4.colliderect(img):
        gameover()
        pygame.quit()

    font1 = font.render(f"SCORE - {score}", True, (255, 255, 255))
    screen.blit(font1, (10, 10))

    def gameover():
        font2 = fonts.render("GAME OVER", True, (255, 255, 255))
        screen.blit(font2, (150, 150))



    pygame.display.update()

pygame.quit()


