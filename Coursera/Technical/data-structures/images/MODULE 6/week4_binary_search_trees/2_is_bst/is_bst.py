#!/usr/bin/python3

import sys, threading

sys.setrecursionlimit(10**7) # max depth of recursion
threading.stack_size(2**25)  # new thread will get stack of such size

def IsBinarySearchTree(tree):
  if len(tree) == 0:                       # an empty tree is a valid BST
    return True
  stack = [(0, -float('inf'), float('inf'))]  # (node index, lowest allowed key, highest allowed key)
  while stack:
    i, low, high = stack.pop()
    key, left, right = tree[i]
    if key < low or key >= high:           # key must satisfy low <= key < high
      return False
    if left != -1:                         # left child must be smaller than this key
      stack.append((left, low, key))
    if right != -1:                        # right child must be equal or bigger than this key
      stack.append((right, key, high))
  return True


def main():
  nodes = int(sys.stdin.readline().strip())
  tree = []
  for i in range(nodes):
    tree.append(list(map(int, sys.stdin.readline().strip().split())))
  if IsBinarySearchTree(tree):
    print("CORRECT")
  else:
    print("INCORRECT")

threading.Thread(target=main).start()