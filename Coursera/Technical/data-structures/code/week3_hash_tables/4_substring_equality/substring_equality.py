# python3                                                   # tells us this is python 3 code

import sys                                                  # import sys so we can read input fast

class Solver:                                               # class that answers the queries
    def __init__(self, s):                                  # runs when we make a new Solver
        self.s = s                                          # save the string
        self.m1 = 1000000007                                # first big prime number
        self.m2 = 1000000009                                # second big prime number
        self.x = 263                                        # x value used in the hash
        n = len(s)                                          # length of the string
        self.h1 = [0] * (n + 1)                             # prefix hashes for the first prime
        self.h2 = [0] * (n + 1)                             # prefix hashes for the second prime
        self.p1 = [1] * (n + 1)                             # powers of x for the first prime
        self.p2 = [1] * (n + 1)                             # powers of x for the second prime
        for i in range(n):                                  # go through the letters one by one
            c = ord(s[i])                                   # number value of this letter
            self.h1[i + 1] = (self.h1[i] * self.x + c) % self.m1  # hash of first i+1 letters (prime 1)
            self.h2[i + 1] = (self.h2[i] * self.x + c) % self.m2  # hash of first i+1 letters (prime 2)
            self.p1[i + 1] = (self.p1[i] * self.x) % self.m1  # next power of x (prime 1)
            self.p2[i + 1] = (self.p2[i] * self.x) % self.m2  # next power of x (prime 2)
    def get_hash(self, a, l):                               # helper that gives the hash of one substring
        v1 = (self.h1[a + l] - self.h1[a] * self.p1[l]) % self.m1  # substring hash with prime 1
        v2 = (self.h2[a + l] - self.h2[a] * self.p2[l]) % self.m2  # substring hash with prime 2
        return (v1, v2)                                     # give back both hashes together
    def ask(self, a, b, l):                                 # check if two substrings are equal
        return self.get_hash(a, l) == self.get_hash(b, l)   # equal if both hashes are the same

s = sys.stdin.readline().strip()                            # read the string, remove the newline at the end
q = int(sys.stdin.readline())                               # read how many queries there are
solver = Solver(s)                                          # make the solver, it builds the hashes once
for i in range(q):                                          # go through the queries one by one
    a, b, l = map(int, sys.stdin.readline().split())        # read the two start positions and the length
    print("Yes" if solver.ask(a, b, l) else "No")           # print Yes if equal, otherwise No