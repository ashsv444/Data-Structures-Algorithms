import matplotlib.pyplot as plt
import time
import random


# function that checks if three points a,b,c are clockwise positioned 
def is_clockwise(a,b,c):
    return (c[1] - a[1]) * (b[0] - a[0]) < (b[1] - a[1]) * (c[0] - a[0])

# compute with naive method the convex hull of the points cloud pts 
# and store it as a list of vectors
def convex_hull_2d_gift_wrapping(pts):
    #Choose left most point as the first point of the hull
    leftmost = pts[0]
    hull = [leftmost]
    
    #The hull, like any polygon, has at least 3 points so continue adding hull points if len(hull) < 3
    #Keep adding hull points until the last hull point added == first hull point (leftmost) i.e the gift has been wrapped
    while len(hull) < 3 or hull[0] != hull[-1]:
        #p1 is a candidate for the next hull point to be added
        for p1 in pts:
            if p1 == hull[-1]: #The next hull point to be added cant be same as the last one added
                continue
            for p2 in pts:
                if p2 == p1 or p2 == hull[-1]: #The third in the clockwise triplet check cant be same as the second or first in the triplet
                    continue
                if is_clockwise(hull[-1], p1, p2) == False: #Breaks if at least one of the possible thirds in the triplet leads to ACW
                    break
            else: #Breaks if all possible thirds in the triplet leads to CW i.e all points to one side of line segment leftmost, p1
                break
        hull += [p1]

    #Once out of the while loop, just return all the hull points save for the last point which is same as the first hull point, leftmost
    return hull[:-1]

#Answer: O(h * n^2). Since the while loop executes once for each hull point added so, in total,
#the while loop executes h times for the number of hull points (or edges; # of edges = # of vertices).
#We just need to multiply the complexity of whats inside the while loop by h.
#Within the while loop there are 2 for loops that are nested, both executing for roughly the number of points in pts i.e n
#so that means the nested for loops are O(n^2) and thus the complexity for the whole function would be O(h * n^2)


# compute with divide and conquer method the convex hull of the points  
# cloud pts and store it as a list of vectors
def convex_hull_2d_divide_conquer(pts):
    if len(pts) <= 4: #Base case
        return convex_hull_2d_gift_wrapping(pts)

    mid = len(pts)//2
    L = convex_hull_2d_divide_conquer(pts[:mid])
    R = convex_hull_2d_divide_conquer(pts[mid:])

    r = max(L, key=lambda x: x[0])  #Rightmost point in L
    l = min(R, key=lambda x: x[0])  #Leftmost point in R

    #Link L and R through r and l
    r_ind = L.index(r)
    L = L[r_ind:] + L[:r_ind]
    l_ind = R.index(l)
    R = R[l_ind:] + R[:l_ind]

    #Circles CW from r (in L) back to r and then crosses over to l (in R) and circles CW back to l and then crosses back over to r (in L) 
    #hull = L + [r] + R + [l]
    hull = L[-1:] + [r] + R + [l] + L[:-1]

    #We start at len(L)-1 since we know all the adjacent triplets before this belong to the convex hull L and are thus CW
    #index = len(L)-1
    index = 0
    
    #Continuosly check if adjacent triplets are CW, deleting points of concavity where needed for n steps or until len(hull <= 3
    #i.e the loop can only exit once the hull is convex
    while index < len(hull) and len(hull) > 3:
        #Check if current adjacent triplets are CW
        if is_clockwise(hull[index], hull[(index+1)%len(hull)], hull[(index+2)%len(hull)]):
            index += 1
        else: #Remove the middle point of concavity
            del hull[(index+1)%len(hull)]
            if index%len(hull) == 0: #Reposition index to the left if current index is oob
                index -= 1
            if index-1 >= 0: #Shift index to the left if current index is not at the start
                index -= 1
    return hull

#Answer: O(n * log n). Splits by O(log n) and merges with O(n).

    
NUMBER_OF_POINTS = 20

# generate random points and sort them accoridng to x coordinate
pts = []
for i in range(NUMBER_OF_POINTS): pts.append([random.random(),random.random()]) 
pts = sorted(pts, key=lambda x: x[0])

# compute the convex hulls
print("Computing convex hull using gift wrapping technique ... ",end="")
t = time.time()
hull_gift_wrapping = convex_hull_2d_gift_wrapping(pts)
print("done ! It took ",time.time() - t," seconds")

print("Computing convex hull using divide and conquer technique ... ",end="")
t = time.time()
hull_divide_conquer = convex_hull_2d_divide_conquer(pts)
print("done ! It took ",time.time() - t," seconds")

# close the convex hull for display
hull_gift_wrapping.append(hull_gift_wrapping[0])
hull_divide_conquer.append(hull_divide_conquer[0])

 display the convex hulls
if NUMBER_OF_POINTS<1000:
    fig = plt.figure()
    ax = fig.add_subplot(131)
    ax.plot([x[0] for x in pts], [x[1] for x in pts], "ko")
    ax.title.set_text('Points')
    ax = fig.add_subplot(132)
    ax.plot([x[0] for x in pts], [x[1] for x in pts], "ko")
    ax.plot([x[0] for x in hull_gift_wrapping], [x[1] for x in hull_gift_wrapping], "ro--")
    ax.title.set_text('Gift Wrapping')
    ax = fig.add_subplot(133)
    ax.plot([x[0] for x in pts], [x[1] for x in pts], "ko")
    ax.plot([x[0] for x in hull_divide_conquer], [x[1] for x in hull_divide_conquer], "ro--")
    ax.title.set_text('Divide/Conquer')
    plt.show(block=False)


    
