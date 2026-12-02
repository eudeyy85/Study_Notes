# python3                                                       # tells us this is python 3 code

import sys                                                      # import sys so we can read input

def solve(k, text, pattern):                                    # find all places with at most k mismatches
    m = (1 << 61) - 1                                           # very big prime number used in the hash
    x = 911382323                                               # x value used in the hash
    n = len(text)                                               # length of the text
    lp = len(pattern)                                           # length of the pattern
    pw = [1] * (max(n, lp) + 1)                                 # powers of x, pw[i] is x to the power i
    for i in range(1, len(pw)):                                 # fill the powers one by one
        pw[i] = pw[i - 1] * x % m                               # next power of x
    ht = [0] * (n + 1)                                          # prefix hashes of the text
    for i in range(n):                                          # go through the letters of the text
        ht[i + 1] = (ht[i] * x + ord(text[i])) % m              # add this letter to the hash
    hp = [0] * (lp + 1)                                         # prefix hashes of the pattern
    for i in range(lp):                                         # go through the letters of the pattern
        hp[i + 1] = (hp[i] * x + ord(pattern[i])) % m           # add this letter to the hash
    result = []                                                 # list to keep the good start positions
    for i in range(n - lp + 1):                                 # try every start position in the text
        mism = 0                                                # number of mismatches found so far
        pos = 0                                                 # how far we are inside the pattern
        while pos < lp and mism <= k:                           # go on while pattern is not finished and mismatches are ok
            lo = 0                                              # smallest match length we can have
            hi = lp - pos                                       # biggest match length we can have
            while lo < hi:                                      # binary search for the longest matching part
                mid = (lo + hi + 1) // 2                        # try the middle length
                a = (ht[i + pos + mid] - ht[i + pos] * pw[mid]) % m  # hash of this part of the text
                b = (hp[pos + mid] - hp[pos] * pw[mid]) % m     # hash of this part of the pattern
                if a == b:                                      # if both hashes are the same
                    lo = mid                                    # this length matches, try a longer one
                else:                                           # if the hashes are different
                    hi = mid - 1                                # this length is too long, try a shorter one
            pos += lo                                           # jump over the matching letters
            if pos < lp:                                        # if the pattern is not finished, we hit a mismatch
                mism += 1                                       # count this mismatch
                pos += 1                                        # skip the mismatching letter
        if mism <= k:                                           # if we had at most k mismatches
            result.append(i)                                    # save this start position
    return result                                               # give back all the good positions

for line in sys.stdin.readlines():                              # go through every input line
    k, t, p = line.split()                                      # each line has k, the text and the pattern
    ans = solve(int(k), t, p)                                   # find the positions with at most k mismatches
    print(len(ans), *ans)                                       # print how many there are, then the positions