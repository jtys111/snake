import pygame
import random

pygame.init()
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
running = True
clock = pygame.time.Clock()

snake = [
     (400, 300)
]



direction = "right"
last_move = 0
score = 0


apple_x = random.randint(0, WIDTH // 20 - 1) * 20
apple_y = random.randint(0, HEIGHT // 20 - 1) * 20

font = pygame.font.SysFont(None, 36)

while running:
        
     for event in pygame.event.get():
          if event.type == pygame.QUIT:
               running = False

     keys = pygame.key.get_pressed()

     if keys[pygame.K_LEFT]:
          direction = "left"

     if keys[pygame.K_RIGHT]:
          direction = "right"
             
     if keys[pygame.K_UP]:
          direction = "up"
             
     if keys[pygame.K_DOWN]:
          direction = "down"


     if pygame.time.get_ticks() - last_move > 150:
          last_move =  pygame.time.get_ticks()
          head_x, head_y = snake[0]
          if direction == "left":
              head_x -= 20
          elif direction == "right":
              head_x += 20
          elif direction == "up":
              head_y -= 20
          elif direction == "down":
              head_y += 20
          snake.insert(0, (head_x, head_y))
          if head_x == apple_x and head_y == apple_y:
               apple_x = random.randint(0, WIDTH // 20 - 1) * 20
               apple_y = random.randint(0, HEIGHT // 20 - 1) * 20
               score += 1
          else:
               snake.pop()
     screen.fill((30, 30, 30))

     score_text = font.render(f"Score: {score}", True, (255, 255, 255))

     screen.blit(score_text, (10, 10))


     if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or (head_x, head_y) in snake[1:]:
          running = False

     
          
          

     snake_colour = (
         (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
         if score >= 10
         else (0, 255, 0)
     )

     for x, y in snake:
         pygame.draw.rect(
         screen,
          snake_colour,
          (x, y, 20, 20)
     )


     pygame.draw.rect(
     screen,
     (255, 0, 0),
          (apple_x, apple_y, 20, 20),
        )
     pygame.display.flip()
     clock.tick(60)

pygame.quit()
