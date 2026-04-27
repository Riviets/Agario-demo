from math import hypot
from pygame import *
from random import randint

my_player = [0, 0, 20]

init()
window = display.set_mode((1000, 800))
clock = time.Clock()
f = font.Font(None, 50)
all_players = []
lose = False


eats = [Food(randint(-2000, 2000), randint(-2000, 2000), 10,
           (randint(0, 255), randint(0, 255), randint(0, 255)))
       for _ in range(300)]
running = True
while running:
   for e in event.get():
       if e.type == QUIT:
           running = False

   window.fill((255, 255, 255))

   to_remove = []
   for eat in eats:
       if eat.check_collision(my_player[0], my_player[1], my_player[2]):
           to_remove.append(eat)
           my_player[2] += int(eat.radius * 0.2)
       else:
           sx = int((eat.x - my_player[0]) * scale + 500)
           sy = int((eat.y - my_player[1]) * scale + 500)
           draw.circle(window, eat.color, (sx, sy), int(eat.radius * scale))

   for eat in to_remove:
       eats.remove(eat)

   display.update()
   clock.tick(60)

   keys = key.get_pressed()
   if keys[K_w]: my_player[1] -= 5
   if keys[K_s]: my_player[1] += 5
   if keys[K_a]: my_player[0] -= 5
   if keys[K_d]: my_player[0] += 5


quit()