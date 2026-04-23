import random

def rrt(draw,grid,start,goal):

    path=[start]

    current=start

    while current!=goal:

        neighbors=[]
        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        for d in directions:

            r=current.row+d[0]
            c=current.col+d[1]

            if 0<=r<len(grid) and 0<=c<len(grid):

                n=grid[r][c]

                if not n.is_obstacle():
                    neighbors.append(n)

        if not neighbors:
            break

        current=random.choice(neighbors)
        current.make_path()
        path.append(current)
        draw()

        if current==goal:
            break

    return path