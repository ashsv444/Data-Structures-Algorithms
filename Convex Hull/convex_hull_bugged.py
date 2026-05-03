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
    hull = L + [r] + R + [l]
    
    l_ind = len(hull)-1
    r_ind = len(L)
    flag = True
    #print("\nEntering")
    while flag and len(hull) > 3:
        print(f"\nl_ind = {l_ind}; r_ind = {r_ind}\n")
        print(f"hull = {hull}")
        flag = False

        #Replace l's direct right neighbour with its own direct right neighbour if (l, right n, right n's right n) is not CW
        if is_clockwise(hull[l_ind], hull[(l_ind+1)%len(hull)], hull[(l_ind+2)%len(hull)]) == False:
            print("\nEntered 1\n")
            flag = True
            r_ind = r_ind-1 if r_ind > (l_ind+1)%len(hull) else r_ind
            del hull[(l_ind+1)%len(hull)]
            l_ind = l_ind-1 if (l_ind+1)%(len(hull)+1) == 0 else l_ind

        #Replace l's direct left neighbour with its own direct left neighbour if (l, left n, left n's left n) is CW
        elif is_clockwise(hull[l_ind], hull[l_ind-1], hull[l_ind-2]):
            print("\nEntered 2\n")
            flag = True
            r_ind = r_ind-1 if r_ind > l_ind-1 and l_ind != 0 else r_ind
            del hull[l_ind-1]
            l_ind = max(0, l_ind-1)
        
        #Replace l with direct right neighbour if (left n, l, right n) is not CW
        elif is_clockwise(hull[l_ind-1], hull[l_ind], hull[(l_ind+1)%len(hull)]) == False:
            print("\nEntered 3\n")
            flag = True
            r_ind = r_ind-1 if r_ind > l_ind else r_ind
            del hull[l_ind]
            l_ind = l_ind%len(hull)

        #Replace r's direct right neighbour with its own direct right neighbour if (r, right n, right n's right n) is not CW
        elif is_clockwise(hull[r_ind], hull[(r_ind+1)%len(hull)], hull[(r_ind+2)%len(hull)]) == False:
            print("\nEntered 4\n")
            flag = True
            l_ind = l_ind-1 if l_ind > (r_ind+1)%len(hull) else l_ind
            del hull[(r_ind+1)%len(hull)]
            r_ind = r_ind-1 if (r_ind+1)%(len(hull)+1) == 0 else r_ind

        #Replace r's direct left neighbour with its own direct left neighbour if (r, left n, left n's left n) is CW
        elif is_clockwise(hull[r_ind], hull[r_ind-1], hull[r_ind-2]):
            print("\nEntered 5\n")
            flag = True
            l_ind = l_ind-1 if l_ind > r_ind-1 and r_ind != 0 else l_ind
            del hull[r_ind-1]
            r_ind = max(0, r_ind-1)
            
        #Replace r with direct right neighbour if (left n, r, right n) is not CW
        elif is_clockwise(hull[r_ind-1], hull[r_ind], hull[(r_ind+1)%len(hull)]) == False:
            print("\nEntered 6\n")
            flag = True
            l_ind = l_ind-1 if l_ind > r_ind else l_ind
            del hull[r_ind]
            r_ind = r_ind%len(hull)

    return hull

#Answer: O(n * log n). Split by O(log n) and merge with O(n).

    
NUMBER_OF_POINTS = 13

# generate random points and sort them accoridng to x coordinate
pts = []
for i in range(NUMBER_OF_POINTS): pts.append([random.random(),random.random()]) 
pts = sorted(pts, key=lambda x: x[0])

pts = [
    [0.2604923103919594, 0.8050278270130223],
    [0.28183784439970383, 0.7558042041572239],
    [0.3101475693193326, 0.7298317482601286],
    [0.420571580830845, 0.25891675029296335],
    [0.4341718354537837, 0.6108869734438016],
    [0.47214271545271336, 0.1007012080683658],
    [0.4765969541523558, 0.5833820394550312],
    [0.47700977655271704, 0.8653099277716401],
    [0.5112747213686085, 0.4049341374504143],
    [0.5486993038355893, 0.014041700164018955],
    [0.6183689966753316, 0.25050634136244054],
    [0.7197046864039541, 0.39882354222426875],
    [0.7837985890347726, 0.30331272607892745],
    [0.8102172359965896, 0.9021659504395827],
    [0.824844977148233, 0.6681532012318508],
    [0.8444218515250481, 0.7579544029403025],
    [0.8988382879679935, 0.6839839319154413],
    [0.9081128851953352, 0.5046868558173903],
    [0.9097462559682401, 0.9827854760376531],
    [0.9130110532378982, 0.9666063677707588],
]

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

# display the convex hulls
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


    
