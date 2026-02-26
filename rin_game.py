import pygame
import sys

# 1️⃣ Initialize Pygame
pygame.init()

# 2️⃣ Create game window
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rin Game")

# 3️⃣ Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# 4️⃣ Font
font = pygame.font.SysFont(None, 30)

# 5️⃣ Rin stats
happiness = 50
message = "Hi Darling! I'm Rin 😎"

# 6️⃣ Buttons
feed_button = pygame.Rect(50, 300, 100, 50)
play_button = pygame.Rect(200, 300, 100, 50)
exit_button = pygame.Rect(350, 300, 100, 50)

# 7️⃣ Game loop
running = True
while running:
    screen.fill(WHITE)  # Background

    # Draw buttons
    pygame.draw.rect(screen, GREEN, feed_button)
    pygame.draw.rect(screen, BLUE, play_button)
    pygame.draw.rect(screen, BLACK, exit_button)

    # Button text
    screen.blit(font.render("Feed", True, WHITE), (feed_button.x + 20, feed_button.y + 15))
    screen.blit(font.render("Play", True, WHITE), (play_button.x + 20, play_button.y + 15))
    screen.blit(font.render("Exit", True, WHITE), (exit_button.x + 20, exit_button.y + 15))

    # Show happiness and message
    screen.blit(font.render(f"Happiness: {happiness}", True, BLACK), (50, 50))
    screen.blit(font.render(message, True, BLACK), (50, 100))

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if feed_button.collidepoint(event.pos):
                happiness += 10
                message = "Yay! I love food 😋"
            if play_button.collidepoint(event.pos):
                happiness += 15
                message = "Woohoo! Playing is fun 😆"
            if exit_button.collidepoint(event.pos):
                running = False

    # Update screen
    pygame.display.flip()

# Quit game
pygame.quit()
sys.exit()
