# class that represents a tree node
class Node:
    def __init__(self, height, left, right, key):
        self.height = height
        self.left = left
        self.right = right
        self.key = key



# class that represents an AVL tree
class AVL_tree:
    
    def __init__(self, root):
        self.root = root
    
    
    # method that adds a node into the AVL tree
    def search_node(self, value):
        stack = []
        t = self.root
        stack.append([t,'o'])        
        while True: 
            if t == None: return stack
            if value > t.key: 
                t = t.right
                stack.append([t,'r'])
            elif value < t.key: 
                t = t.left
                stack.append([t,'l'])
            else: return stack


    # method that computes the height of a node t and also detects unbalanced
    # between the left and right childs
    def compute_height(self, t):
        unbalanced = False
        def get_height(t):
            nonlocal unbalanced
            if t == None: return 0
            R = get_height(t.right)
            L = get_height(t.left)
            unbalanced = True if abs(L-R) > 1 else False
            return 1 + max(L,R)
        t.height = get_height(t)
        return unbalanced
            
    
    # method that applies a rotation correction
    def rotation_tree(self,a,z,y,x):
        if x.key > y.key and y.key > z.key: #single rotation
            z.right = y.left
            y.left = z
            if a:
                if a.left == z:
                    a.left = y
                else:
                    a.right = y
            else:
                self.root = y

        elif x.key < y.key and y.key < z.key: #single rotation
            z.left = y.right
            y.right = z
            if a:
                if a.left == z:
                    a.left = y
                else:
                    a.right = y
            else:
                self.root = y

        elif y.key > z.key and x.key < y.key: #double rotation
            z.right = x.left
            y.left = x.right
            x.left = z
            x.right = y
            if a:
                if a.left == z:
                    a.left = x
                else:
                    a.right = x
            else:
                self.root = x

        elif x.key > y.key and y.key < z.key: # double rotation
            z.left = x.right
            y.right = x.left
            x.left = y
            x.right = z
            if a:
                if a.left == z:
                    a.left = x
                else:
                    a.right = x
            else:
                self.root = x

        self.compute_height(x)
        self.compute_height(y)
        self.compute_height(z)
        #self.compute_height(a)

        
    # method that will look for possible unbalances in the tree after a node has been added
    def backtrack_height_from_add(self, path):
        path = [p[0] for p in path]
        v = path.pop() #node added
        while len(path) > 0:
            z = path.pop()
            if self.compute_height(z): #check if unbalanced while also updating height regardless of balance
                a = path[-1] if path else None #ancestor of z
                y = z.left if v.key < z.key else z.right #on the path from z to v
                x = y.left if v.key < y.key else y.right #on the path from y to v
                self.rotation_tree(a,z,y,x)


    # method that will look for possible unbalances in the tree after a node has been removed
    def backtrack_height_from_remove(self, path):
        path = [p[0] for p in path]
        v = path.pop() #node deleted (or replacement node)
        while len(path) > 0:
            z = path.pop()
            a = path[-1] if path else None
            #a exists and is not the parent of z, i.e a is not on the path from z to root
            if a and a.left != z and a.right != z:
                #z is the deleted node, where v (replacement) should be 
                if a.left == v or a.right == v:
                    z = v
                else: #a is the deleted node, where v (replacement) should be
                    a = v
                    path[-1] = a
            if self.compute_height(z): #if unbalanced
                #y is not an ancestor of v. When v is z in the case of replacement, y will take left path as the replacement is from the right subtree
                y = z.right if v.key < z.key else z.left
                if y == None:
                    y = z.left if z.left else z.right
                left_height = y.left.height if y.left else 0
                right_height = y.right.height if y.right else 0
                if left_height == right_height:
                    x = y.left if y.key < z.key else y.right #prep for simple rotation
                else:
                    x = y.left if left_height > right_height else y.right #choose the bigger height
                self.rotation_tree(a,z,y,x)

    
    # method that adds a node into the AVL tree
    def add_node(self, value):
        new = Node(height=1, left=None, right=None, key=value)
        path = self.search_node(value)
        t = path[-1][0]
        if t == None: #value not found in tree
            prev = path[-2][0] if len(path) > 1 else None
            if prev == None:
                self.root = new
            elif value > prev.key:
                prev.right = new
            else:
                prev.left = new
            path[-1] = [new, path[-1][1]]
            self.backtrack_height_from_add(path)
            return new


    # method that removes a node from the AVL tree
    def remove_node(self, value):
        path = self.search_node(value)
        t = path[-1][0]
        if t: #value found in tree
            prev = path[-2][0] if len(path) > 1 else None
            if t.left == None or t.right == None:
                if prev == None:
                    self.root = t.left if t.left else t.right
                elif value > prev.key:
                    prev.right = t.left if t.left else t.right
                else:
                    prev.left = t.left if t.left else t.right
            else:
                replace, rparent = t.right, t
                path += [[replace, 'r']]
                while replace.left: #find the smallest value in the right subtree of the node to be removed (this node has no left child)
                    replace, rparent = replace.left, replace
                    path += [[replace, 'l']]
                if rparent != t:
                    rparent.left = replace.right
                    replace.right = t.right
                replace.left = t.left
                if prev == None:
                    self.root = replace
                elif value > prev.key:
                    prev.right = replace
                else:
                    prev.left = replace
            t.left, t.right = None, None
            self.backtrack_height_from_remove(path)
            return t
               
