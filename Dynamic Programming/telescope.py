import random 
import time
import math

# this function checks if two tasks are conflicting. It assumes L is sorted according to starting time
def is_conflict(L):
    for i in range(len(L)-1):
        if L[i][1] > L[i+1][0]: return True
    return False

# this function makes a random search for assignments
def random_search(L):
    vec_assignment = [0]*len(L)
    
    while True:         
        non_conflicting_tasks = []
        for i,el in enumerate(L):
            if vec_assignment[i] == 0:
                vec_assignment[i] = 1
                assignment = [L[k] for k in range(len(L)) if vec_assignment[k]==1 ]
                if not is_conflict(assignment):
                    non_conflicting_tasks.append(i)
                vec_assignment[i] = 0
                        
        if len(non_conflicting_tasks)==0:
            assignment = [L[k] for k in range(len(L)) if vec_assignment[k]==1 ]
            val = sum([k[2] for k in assignment])
            return (val,assignment)
        
        i = non_conflicting_tasks[random.randint(0,len(non_conflicting_tasks)-1)]
        vec_assignment[i] = 1        


# this function makes a brute force search for assignments
def brute_force(L):
    n = len(L)
    bestSub = (0,[]) #Stores the current best subset of requests
    for x in range(2**n):
        s = format(x, str(n)+'b')
        sub = [L[i] for i in range(len(s)) if s[i] == '1'] #Retrieve current reqs subset based on the binary string
        benefit = sum([req[2] for req in sub])
        if not is_conflict(sub): #if sub has no conflict
            bestSub = (benefit, sub) if bestSub[0] < benefit else bestSub #sub replaces bestSub if its more beneficial
    return bestSub


# this function makes a greedy force search for assignments
def greedy(L):
    #sort requests by decreasing benefit
    L.sort(key=lambda x: x[2], reverse=True)
    greedySub = (0,[])
    for req in L:
        #if no conflicts when req is added to greedySub,
        #then add it (the current highest benefit non-conflict req that has not been added)
        if not is_conflict(greedySub[1]+[req]):
            greedySub = (greedySub[0]+req[2], greedySub[1]+[req]) #update benefit and list of reqs
    return greedySub


# this function makes a dynamic programing search for assignments
def dynamic_prog(L):
    #sort requests by end time
    L.sort(key=lambda x: x[1])
    n = len(L)
    #B[i] stores max benefit for first i reqs i.e ith solution
    #prev[i] stores k, where kth solution (k<i) was used in ith solution
    #last[i] stores position in L of last req inside ith solution
    B, prev, last = [0]*(n+1), [0]*(n+1), [0]*(n+1)
    B[1] = L[0][2]
    for i in range(2, n+1):
        #If there is a conflict, we either add new req (if benefit increases) or we dont (no increase), else adding is always better
        #Find the largest j < i where jth solution will not conflict with new req (Note: all k <= j also meets non-conflict criteria)
        #Equivalently, find largest j where L[last[j]][1] <= L[i-1][0] (any conflict arises from last req in the solution and new req)
        #Since the kth solutions' (1<=k<=i-1) last reqs are sorted by end time, we can use binary search to find j instead of a backwards linear search
        j, low, high = 0, 1, i-1 #initialise j as 0 (for when there is no non-conflict)
        while low <= high:
            mid = (low+high)//2
            if L[last[mid]][1] <= L[i-1][0]: #end <= start so its a non-conflict
                j = mid #save as potential largest j and continue search
                low = mid+1
            else:
                high = mid-1
        #B[i] is either B[i-1] (new req not added) or B[j] + benefit of new req, whichever is more beneficial
        if B[i-1] >= B[j] + L[i-1][2]:
            B[i] = B[i-1]
            prev[i] = prev[i-1]
            last[i] = last[i-1]
        else: #new req added
            B[i] = B[j] + L[i-1][2]
            prev[i] = j
            last[i] = i-1
    #Backtrack to get optimal reqs for nth solution
    curr, OPTreqs = n, []
    while curr > 0:
        OPTreqs.append(L[last[curr]])
        curr = prev[curr]
    OPTreqs.reverse()
    return B[n], OPTreqs


# this function prints the taskes
def print_tasks(L):
    for i,t in enumerate(L):
        print("task %2i (b=%2i):" %(i,t[2]),end="")
        print(" "*round(t[0]/10) + "-"*round((t[1]-t[0])/10))
        

# this function tests and times a telescope tasks assignment search
def test_telescope(algo,my_tab,display):
    tab = my_tab.copy()
    print("testing",algo,str(" "*(14-len(algo))),"... ",end='')
    t = time.time()
    (max_temp,assignment_temp) = eval(algo + "(tab)")
    print("done ! It took {:.2f} seconds".format(time.time() - t))
    if max_temp!=None:
        print("Solution with benefit = %i" %(max_temp),end='\n')
    if display: 
        if assignment_temp!=None:
            print_tasks(assignment_temp)
            print()
    

MAX_BENEFIT = 99
MAX_START_TIME = 500
MAX_DURATION = 250

NUMBER_OF_ELEMENTS = 10
print("\n ******** Testing to solve for %i events ********" %(NUMBER_OF_ELEMENTS))
val = [(random.randint(1, MAX_START_TIME),random.randint(1, MAX_DURATION),random.randint(1, MAX_BENEFIT)) for i in range(NUMBER_OF_ELEMENTS)] 
tab = sorted([(val[i][0],val[i][0]+val[i][1],val[i][2]) for i in range(NUMBER_OF_ELEMENTS)])
print("Problem instance: ")
print_tasks(tab)
print("")
test_telescope("random_search",tab,True)
test_telescope("brute_force",tab,True)
test_telescope("greedy",tab,True)
test_telescope("dynamic_prog",tab,True)


NUMBER_OF_ELEMENTS = 25
print("\n ******** Testing to solve for %i events ********" %(NUMBER_OF_ELEMENTS))
val = [(random.randint(1, MAX_START_TIME),random.randint(1, MAX_DURATION),random.randint(1, MAX_BENEFIT)) for i in range(NUMBER_OF_ELEMENTS)] 
tab = sorted([(val[i][0],val[i][0]+val[i][1],val[i][2]) for i in range(NUMBER_OF_ELEMENTS)])
test_telescope("random_search",tab,False)
test_telescope("brute_force",tab,False)
test_telescope("greedy",tab,False)
test_telescope("dynamic_prog",tab,False)

