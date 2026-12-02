# python3

import sys, threading               # bring in the sys and threading modules
sys.setrecursionlimit(10**6)        # allow very deep recursion
threading.stack_size(2**27)         # give the new thread a big stack

class TreeOrders:                              # class that holds the tree and its traversals
  def read(self):                              # method to read the tree from input
    self.n = int(sys.stdin.readline())         # read how many nodes there are
    self.key = [0 for i in range(self.n)]      # list to store the key of each node
    self.left = [0 for i in range(self.n)]     # list to store the left child index
    self.right = [0 for i in range(self.n)]    # list to store the right child index
    for i in range(self.n):                    # go through each node line
      [a, b, c] = map(int, sys.stdin.readline().split())  # read key, left, right as numbers
      self.key[i] = a                          # save the key of node i
      self.left[i] = b                         # save the left child of node i
      self.right[i] = c                        # save the right child of node i

  def inOrder(self):                       # method for in-order traversal
    self.result = []                       # start with an empty result list
    self._in(0)                            # start from the root which is index 0
    return self.result                     # give back the final list

  def _in(self, i):                        # helper that visits node i
    if i == -1 or self.n == 0:             # stop if no child or tree is empty
      return                               # go back without doing anything
    self._in(self.left[i])                 # first visit the left child
    self.result.append(self.key[i])        # then add this node's key
    self._in(self.right[i])                # last visit the right child

  def preOrder(self):                      # method for pre-order traversal
    self.result = []                       # start with an empty result list
    self._pre(0)                           # start from the root which is index 0
    return self.result                     # give back the final list

  def _pre(self, i):                       # helper that visits node i
    if i == -1 or self.n == 0:             # stop if no child or tree is empty
      return                               # go back without doing anything
    self.result.append(self.key[i])        # first add this node's key
    self._pre(self.left[i])                # then visit the left child
    self._pre(self.right[i])               # last visit the right child

  def postOrder(self):                     # method for post-order traversal
    self.result = []                       # start with an empty result list
    self._post(0)                          # start from the root which is index 0
    return self.result                     # give back the final list

  def _post(self, i):                      # helper that visits node i
    if i == -1 or self.n == 0:             # stop if no child or tree is empty
      return                               # go back without doing anything
    self._post(self.left[i])               # first visit the left child
    self._post(self.right[i])              # then visit the right child
    self.result.append(self.key[i])        # last add this node's key

def main():                 # main function that runs the program
    tree = TreeOrders()     # make a new tree object
    tree.read()             # read the tree from input
    print(" ".join(str(x) for x in tree.inOrder()))     # print in-order result with spaces
    print(" ".join(str(x) for x in tree.preOrder()))    # print pre-order result with spaces
    print(" ".join(str(x) for x in tree.postOrder()))   # print post-order result with spaces

threading.Thread(target=main).start()   # run main in a new thread with the big stack