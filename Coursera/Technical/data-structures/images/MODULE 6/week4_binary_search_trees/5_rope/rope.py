# python3

import sys

class Rope:
    def __init__(self, s):
        self.s = s
    def result(self):
        return self.s
    def process(self, i, j, k):
        sub = self.s[i:j+1]                   # cut out the piece from i to j
        rest = self.s[:i] + self.s[j+1:]      # the string left after removing that piece
        self.s = rest[:k] + sub + rest[k:]    # put the piece back after the first k letters of the rest

rope = Rope(sys.stdin.readline().strip())
q = int(sys.stdin.readline())
for _ in range(q):
    i, j, k = map(int, sys.stdin.readline().strip().split())
    rope.process(i, j, k)
print(rope.result())
