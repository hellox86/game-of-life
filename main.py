import numpy as np
import pygame
import math

W = 800
H = 600
CS = 20

pygame.init()
screen = pygame.display.set_mode((W, H))

pygame.display.set_caption('game-of-life')

programIcon = pygame.image.load('icon.png')
pygame.display.set_icon(programIcon)

clock = pygame.time.Clock()
game_state = False

run = True
board = np.zeros((H//CS, W//CS), dtype=bool)  
def count_neighbors(x, y):
    c = 0
    if x+1 < W//CS and board[y][x+1]: c+=1
    if x-1 > 0 and board[y][x-1]: c+=1
    if y+1 < H//CS and board[y+1][x]: c+=1
    if y-1 > 0 and board[y-1][x]: c+=1
    if x+1 < W//CS and y+1 < H//CS and board[y+1][x+1]: c+=1
    if x-1 > 0 and y+1 < H//CS and board[y+1][x-1]: c+=1
    if x+1 < W//CS and y-1 > 0 and board[y-1][x+1]: c+=1
    if x-1 > 0 and y-1 > 0 and board[y-1][x-1] : c+=1
    return c
def game():
    death = []
    life = []
    for y in range(0, H, CS):
        for x in range(0, W, CS):
            rect = (x, y, CS, CS)
            yi = y//CS
            xi = x//CS
            color = "WHITE"
            neighbors = -1
            if (game_state): neighbors = count_neighbors(xi, yi)
            if board[yi,xi]: 
                color = "BLACK"
                if not(neighbors == 2 or neighbors == 3) and neighbors != -1:
                    death.append((xi, yi))
            else:
                if neighbors == 3:
                    life.append((xi, yi))   
            pygame.draw.rect(screen, color, rect, 0)
            pygame.draw.rect(screen, "BLACK", rect, 1)
    for cell in death:
                board[cell[1],cell[0]] = False
    for cell in life:
                board[cell[1],cell[0]] = True
 

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN and not game_state:    
            x, y = event.pos
            xi = x//CS
            yi = y//CS
            if event.button == 1 and board[yi,xi] == False:
                board[yi,xi] = True
            elif event.button == 3 and board[yi,xi] == True:
                board[yi,xi] = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                print("Game started")
                game_state = True
            elif event.key == pygame.K_c:
                print("Game stopped")
                game_state = False
            elif event.key == pygame.K_ESCAPE:
                run = False
    screen.fill("white")  
    game()
    pygame.display.flip()
    clock.tick(10)

pygame.quit()