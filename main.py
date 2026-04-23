import pygame
import turtle

from spot import Spot
from astar import astar
from dijkstra import dijkstra
from rrt import rrt

WIDTH=600
ROWS=30

pygame.init()

WIN=pygame.display.set_mode((WIDTH,WIDTH))
pygame.display.set_caption("Robot Path Planner")

def make_grid(rows,width):

    grid=[]
    gap=width//rows

    for i in range(rows):
        grid.append([])
        for j in range(rows):
            spot=Spot(i,j,gap)
            grid[i].append(spot)

    return grid

def draw_grid(win,rows,width):

    gap=width//rows

    for i in range(rows):

        pygame.draw.line(win,(200,200,200),(0,i*gap),(width,i*gap))
        pygame.draw.line(win,(200,200,200),(i*gap,0),(i*gap,width))

def draw(win,grid,rows,width):

    win.fill((255,255,255))

    for row in grid:
        for spot in row:
            spot.draw(win)

    draw_grid(win,rows,width)

    pygame.display.update()

def get_clicked_pos(pos,rows,width):

    gap=width//rows

    x,y=pos

    row=y//gap
    col=x//gap

    return row,col


def animate(path):

    screen = turtle.Screen()
    screen.title("Path Animation")

    # Marker turtle (for start & goal)
    marker = turtle.Turtle()
    marker.hideturtle()
    marker.penup()

    rabbit = turtle.Turtle()
    rabbit.shape("turtle")
    rabbit.color("orange")
    rabbit.pensize(3)
    rabbit.speed(1)

    # START
    start = path[0]
    sx = start.x + start.width//2 - WIDTH//2
    sy = -(start.y + start.width//2 - WIDTH//2)

    marker.goto(sx, sy)
    marker.dot(20, "red")
    marker.write(" Start", font=("Arial",12,"bold"))

    # GOAL
    goal = path[-1]
    gx = goal.x + goal.width//2 - WIDTH//2
    gy = -(goal.y + goal.width//2 - WIDTH//2)

    marker.goto(gx, gy)
    marker.dot(20, "green")
    marker.write(" Goal", font=("Arial",12,"bold"))
    rabbit.penup()
    rabbit.goto(sx, sy)

    # Start drawing path
    rabbit.pencolor("black")
    rabbit.pendown()

    for spot in path:

        x = spot.x + spot.width//2 - WIDTH//2
        y = -(spot.y + spot.width//2 - WIDTH//2)

        rabbit.goto(x, y)


def main():

    grid=make_grid(ROWS,WIDTH)

    start=None
    goal=None

    run=True

    while run:

        draw(WIN,grid,ROWS,WIDTH)

        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                run=False

            if pygame.mouse.get_pressed()[0]:

                pos=pygame.mouse.get_pos()
                row,col=get_clicked_pos(pos,ROWS,WIDTH)
                spot=grid[row][col]

                if not start:
                    start=spot
                    start.make_start()

                elif not goal:
                    goal=spot
                    goal.make_goal()

                else:
                    spot.make_obstacle()

            elif pygame.mouse.get_pressed()[2]:

                pos=pygame.mouse.get_pos()
                row,col=get_clicked_pos(pos,ROWS,WIDTH)
                spot=grid[row][col]

                spot.reset()

                if spot==start:
                    start=None

                elif spot==goal:
                    goal=None

            if event.type==pygame.KEYDOWN and start and goal:

                if event.key==pygame.K_a:

                    path=astar(
                        lambda:draw(WIN,grid,ROWS,WIDTH),
                        grid,
                        start,
                        goal
                    )

                    animate(path)

                elif event.key==pygame.K_d:

                    path=dijkstra(
                        lambda:draw(WIN,grid,ROWS,WIDTH),
                        grid,
                        start,
                        goal
                    )

                    animate(path)

                elif event.key==pygame.K_r:

                    path=rrt(
                        lambda:draw(WIN,grid,ROWS,WIDTH),
                        grid,
                        start,
                        goal
                    )

                    animate(path)

    pygame.quit()

main()