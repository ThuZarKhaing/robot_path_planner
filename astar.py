import heapq
import pygame
import time

def heuristic(p1,p2):
    x1,y1=p1
    x2,y2=p2
    return abs(x1-x2)+abs(y1-y2)

def reconstruct_path(came_from,current,draw):
    path=[]
    while current in came_from:
        current=came_from[current]
        current.make_path()
        path.append(current)
        draw()
        time.sleep(0.03)

    path.reverse()
    return path

def astar(draw,grid,start,goal):

    count=0
    open_set=[]
    heapq.heappush(open_set,(0,count,start))

    came_from={}

    g_score={spot:float("inf") for row in grid for spot in row}
    g_score[start]=0

    f_score={spot:float("inf") for row in grid for spot in row}
    f_score[start]=heuristic((start.row,start.col),(goal.row,goal.col))

    open_hash={start}

    while open_set:

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()

        current=heapq.heappop(open_set)[2]
        open_hash.remove(current)

        if current==goal:
            path=reconstruct_path(came_from,goal,draw)
            goal.make_goal()
            start.make_start()
            return path

        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        for d in directions:

            r=current.row+d[0]
            c=current.col+d[1]

            if 0<=r<len(grid) and 0<=c<len(grid):

                neighbor=grid[r][c]

                if neighbor.is_obstacle():
                    continue

                temp=g_score[current]+1

                if temp<g_score[neighbor]:

                    came_from[neighbor]=current
                    g_score[neighbor]=temp
                    f_score[neighbor]=temp+heuristic(
                        (neighbor.row,neighbor.col),
                        (goal.row,goal.col)
                    )

                    if neighbor not in open_hash:

                        count+=1
                        heapq.heappush(
                            open_set,
                            (f_score[neighbor],count,neighbor)
                        )
                        open_hash.add(neighbor)
                        neighbor.make_open()

        draw()

        if current!=start:
            current.make_closed()

    return []