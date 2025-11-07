# snake_game.py

import pygame
import random
import queue

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Clock
CLOCK = pygame.time.Clock()
SNAKE_BLOCK = 10
SNAKE_SPEED = 15

FONT_STYLE = pygame.font.SysFont(None, 35)

def message(msg, color):
    mesg = FONT_STYLE.render(msg, True, color)
    WIN.blit(mesg, [WIDTH / 6, HEIGHT / 3])

def draw_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(WIN, WHITE, [x[0], x[1], snake_block, snake_block])

def game_loop(direction_queue):
    game_over = False
    game_close = False

    # Initial position of the snake
    x1 = WIDTH / 2
    y1 = HEIGHT / 2
    x1_change = 0  # Start stationary
    y1_change = 0

    # Initialize snake list and length
    snake_list = [[x1, y1]]
    length_of_snake = 1

    # Generate initial food position
    foodx = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 10.0) * 10.0
    foody = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 10.0) * 10.0

    try:
        while not game_over:

            while game_close:
                try:
                    WIN.fill(BLACK)
                    message("You Lost! Press Q-Quit or C-Play Again", RED)
                    pygame.display.update()

                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:  # Handle window close event
                            game_over = True
                            game_close = False
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_q:
                                game_over = True
                                game_close = False
                            if event.key == pygame.K_c:
                                game_loop(direction_queue)
                except pygame.error as e:
                    print(f"Pygame error: {e}")
                    break

            # Check for hand direction from the queue
            try:
                direction = direction_queue.get_nowait()
                if direction == "LEFT":
                    x1_change = -SNAKE_BLOCK
                    y1_change = 0
                elif direction == "RIGHT":
                    x1_change = SNAKE_BLOCK
                    y1_change = 0
                elif direction == "UP":
                    x1_change = 0
                    y1_change = -SNAKE_BLOCK
                elif direction == "DOWN":
                    x1_change = 0
                    y1_change = SNAKE_BLOCK
            except queue.Empty:
                pass  # No new direction available, continue with current movement

            # Update snake position
            x1 += x1_change
            y1 += y1_change

            # Boundary check
            if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
                game_close = True

            WIN.fill(BLACK)
            pygame.draw.rect(WIN, RED, [foodx, foody, SNAKE_BLOCK, SNAKE_BLOCK])
            snake_head = [x1, y1]
            snake_list.append(snake_head)
            if len(snake_list) > length_of_snake:
                del snake_list[0]

            # Check for self-collision
            for segment in snake_list[:-1]:
                if segment == snake_head:
                    game_close = True

            # Draw the snake
            draw_snake(SNAKE_BLOCK, snake_list)
            pygame.display.update()

            # Check if snake eats the food
            if x1 == foodx and y1 == foody:
                foodx = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 10.0) * 10.0
                foody = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 10.0) * 10.0
                length_of_snake += 1

            CLOCK.tick(SNAKE_SPEED)

    except pygame.error as e:
        print(f"Pygame error: {e}")
    finally:
        pygame.quit()

if __name__ == "__main__":
    game_loop()