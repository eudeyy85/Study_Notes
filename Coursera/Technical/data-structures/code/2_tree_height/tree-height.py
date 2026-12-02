# python3

import sys, threading     # sys for fast input, threading for the big stack
sys.setrecursionlimit(10**7) # max depth of recursion
threading.stack_size(2**27)  # new thread will get stack of such size

class TreeHeight:      # holds the tree and computes its height
        def read(self):   # read the input
                self.n = int(sys.stdin.readline())       # number of vertices
                self.parent = list(map(int, sys.stdin.readline().split()))  # parent of each vertex

        def compute_height(self):   # find the height of the tree
                children = [[] for _ in range(self.n)]   # children[v] = list of v's children
                root = -1    # will hold the root vertex
                for i in range(self.n):   # go through every vertex
                        if self.parent[i] == -1:    # parent -1 means i is the root
                                root = i   # remember the root
                        else:    # i has a parent
                                children[self.parent[i]].append(i)  # add i to its parent's children list

                height = 0     # counts the levels of the tree
                level = [root]       # level 1 = just the root
                while level:       # keep going while the level has vertices
                        height += 1      # we reached one more level
                        next_level = []    # vertices of the level below
                        for node in level:  # for each vertex in the current level
                                next_level.extend(children[node])  # add all its children to the next level
                        level = next_level    # move down one level
                return height     # number of levels = tree height

def main():     # entry point run by the thread
  tree = TreeHeight()      # create a tree object
  tree.read()     # read the input into it
  print(tree.compute_height())     # print only the height

threading.Thread(target=main).start()     # run main in a thread with the big stack