# python3                                                       # tells us this is python 3 code

import sys                                                      # import sys so we can read input
from collections import namedtuple                              # namedtuple to store the answer

Answer = namedtuple('answer_type', 'i j len')                   # answer has start in s, start in t, and length

def prefix_hashes(s, x, m):                                     # helper that gives the prefix hashes of a string
    h = [0] * (len(s) + 1)                                      # h[k] is the hash of the first k letters
    for k in range(len(s)):                                     # go through the letters one by one
        h[k + 1] = (h[k] * x + ord(s[k])) % m                   # add this letter to the hash
    return h                                                    # give back the list of hashes

def solve(s, t):                                                # function that finds the longest common substring
    m1 = 1000000007                                             # first big prime number
    m2 = 1000000009                                             # second big prime number
    x = 263                                                     # x value used in the hash
    n = max(len(s), len(t)) + 1                                 # biggest power of x we can need
    p1 = [1] * n                                                # powers of x for the first prime
    p2 = [1] * n                                                # powers of x for the second prime
    for k in range(1, n):                                       # fill the powers one by one
        p1[k] = p1[k - 1] * x % m1                              # next power of x (prime 1)
        p2[k] = p2[k - 1] * x % m2                              # next power of x (prime 2)
    hs1 = prefix_hashes(s, x, m1)                               # prefix hashes of s (prime 1)
    hs2 = prefix_hashes(s, x, m2)                               # prefix hashes of s (prime 2)
    ht1 = prefix_hashes(t, x, m1)                               # prefix hashes of t (prime 1)
    ht2 = prefix_hashes(t, x, m2)                               # prefix hashes of t (prime 2)

    def check(l):                                               # check if a common substring of length l exists
        seen = {}                                               # dictionary: hash of s substring -> start position
        for i in range(len(s) - l + 1):                         # go through every substring of s with length l
            key = ((hs1[i + l] - hs1[i] * p1[l]) % m1,          # hash of this substring (prime 1)
                   (hs2[i + l] - hs2[i] * p2[l]) % m2)          # hash of this substring (prime 2)
            seen[key] = i                                       # save where this hash was found in s
        for j in range(len(t) - l + 1):                         # go through every substring of t with length l
            key = ((ht1[j + l] - ht1[j] * p1[l]) % m1,          # hash of this substring (prime 1)
                   (ht2[j + l] - ht2[j] * p2[l]) % m2)          # hash of this substring (prime 2)
            if key in seen:                                     # if s has a substring with the same hash
                return (seen[key], j)                           # give back the two start positions
        return None                                             # no common substring of this length

    ans = Answer(0, 0, 0)                                       # best answer so far, start with length 0
    lo = 0                                                      # smallest length we still need to try
    hi = min(len(s), len(t))                                    # biggest possible length
    while lo <= hi:                                             # keep going while there are lengths to try
        mid = (lo + hi) // 2                                    # try the middle length
        res = check(mid)                                        # look for a common substring of this length
        if res is not None:                                     # if we found one
            ans = Answer(res[0], res[1], mid)                   # save it as the best answer
            lo = mid + 1                                        # now try a longer length
        else:                                                   # if we did not find one
            hi = mid - 1                                        # now try a shorter length
    return ans                                                  # give back the best answer

for line in sys.stdin.readlines():                              # go through every input line
    s, t = line.split()                                         # each line has two strings s and t
    ans = solve(s, t)                                           # find the longest common substring
    print(ans.i, ans.j, ans.len)                                # print start in s, start in t, and length
    