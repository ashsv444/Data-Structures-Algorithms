import random 
import time
import math


def bubble_sort(my_list):       
    # do n passes on the list
    swapped = True
    while swapped:
       swapped = False   

	   # check neighbours and swap them if needed     
       for j in range(len(my_list)-1):
           if my_list[j] > my_list[j+1]:
               temp = my_list[j]
               my_list[j] = my_list[j+1]
               my_list[j+1] = temp     
               swapped = True


def selection_sort(my_list):  
    for i in range(len(my_list)-1): # perform n-1 passes
        
    	# find the minimum in the unsorted part of my_list 
        min_index = i
        for j in range(i+1,len(my_list)):
            if my_list[j]< my_list[min_index]:
                min_index = j
            
        # swap this min element with the first unsorted element from my_list 
        temp = my_list[i]
        my_list[i] = my_list[min_index]
        my_list[min_index] = temp 


def insertion_sort(my_list):
    i = 1                   # i is the size of the sorted list
    while i < len(my_list): # while the list is not sorted yet
    	j = i
    
    	# place the element j at the proper place in the sorted list
    	while j > 0 and my_list[j-1] > my_list[j]:
    	  # swap 
    	  temp = my_list[j]
    	  my_list[j] = my_list[j-1]
    	  my_list[j-1] = temp
    	  j = j - 1 
            
    	i = i + 1


def merge_sort(my_list):
    # if the list is empty or contains just one element, no need to sort 
    if len(my_list) <= 1: return my_list
     
    # we divide the work in two halves, and sort them recursively
    mid = int(len(my_list) / 2)
    left = merge_sort(my_list[:mid])      
    right = merge_sort(my_list[mid:])   
    
    # merge the two sorted halves, while keeping the list sorted
    my_sorted_list = []
    while left != [] or right != []: 
        if left == []: my_sorted_list.append(right.pop(0))  # left is empty
        elif right == []: my_sorted_list.append(left.pop(0)) # right is empty
        elif left[0] < right[0]: my_sorted_list.append(left.pop(0))
        else:  my_sorted_list.append(right.pop(0))
    
    return my_sorted_list



def quick_sort(my_list):
    # if the list is empty or contains just one element, no need to sort 
    if len(my_list) <= 1: return my_list
     
    #choose random pivot, then create 3 lists containing values <, =, > pivot
    pivot = my_list[random.randint(0, len(my_list)-1)]
    left, pivots, right = [], [], []
    for x in my_list:
        if x < pivot:
            left += [x]
        elif x > pivot:
            right += [x]
        else:
            pivots += [x]

    #recursively sort the left and right lists
    return quick_sort(left) + pivots + quick_sort(right)
    
def add_to_heap(heap,element):
    heap += [element]

    i = len(heap)-1
    while i > 0:
        #swap if parent is bigger 
        if heap[i] < heap[math.ceil(i/2)-1]:
            heap[i], heap[math.ceil(i/2)-1] = heap[math.ceil(i/2)-1], heap[i]
            i = math.ceil(i/2)-1
        else:
            break
    
def remove_min_from_heap(heap):
    if heap == []:
        return None
    if len(heap) == 1:
        return heap.pop()
        
    heap[0], heap[-1] = heap[-1], heap[0]
    element = heap.pop()
    
    i = 0
    min_i = 0
    while True:
        l_child = 2*i + 1
        r_child = 2*i + 2

        #find smallest of parent and children if exists, and swap
        if l_child < len(heap) and heap[min_i] > heap[l_child]:
            min_i = l_child
        if r_child < len(heap) and heap[min_i] > heap[r_child]:
            min_i = r_child
        if i != min_i:
            heap[i], heap[min_i] = heap[min_i], heap[i]
            i = min_i
        else:
            break
        
    return element

def heap_sort(my_list):
    heap = []
    for x in my_list:
        add_to_heap(heap, x)

    my_sorted_list = []
    while heap:
        my_sorted_list += [remove_min_from_heap(heap)]

    return my_sorted_list
        



def test_sorting(algo,my_tab,display):
    tab = my_tab.copy()
    print("testing",algo,str(" "*(14-len(algo))),"... ",end='')
    t = time.time()
    temp = eval(algo + "(tab)")
    if temp != None: tab = temp
    print("done ! It took {:.2f} seconds".format(time.time() - t))
    if display: print(tab,end='\n\n')
    

print("\n ******** Testing to sort a small table of 30 elements ********")
NUMBER_OF_ELEMENTS = 30
tab = [random.randint(1, 40) for i in range(NUMBER_OF_ELEMENTS)] 
#tab = list(set([random.randint(1, 40) for i in range(NUMBER_OF_ELEMENTS)]))
print("Original table: ")
print(tab,end='\n\n')
test_sorting("bubble_sort",tab,True)
test_sorting("selection_sort",tab,True)
test_sorting("insertion_sort",tab,True)
test_sorting("merge_sort",tab,True)
test_sorting("quick_sort",tab,True)
test_sorting("heap_sort",tab,True)

print("\n ******** Testing to sort a big table of 5000 elements ********")
NUMBER_OF_ELEMENTS = 5000
tab = list(set([random.random() for i in range(NUMBER_OF_ELEMENTS)]))
test_sorting("bubble_sort",tab,False)
test_sorting("selection_sort",tab,False)
test_sorting("insertion_sort",tab,False)
test_sorting("merge_sort",tab,False)
test_sorting("quick_sort",tab,False)
test_sorting("heap_sort",tab,False)
