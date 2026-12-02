# python3                                                   # tells us this is python 3 code

def read_input():                                           # function to read the input
    return (input().rstrip(), input().rstrip())             # read pattern and text, remove extra spaces at the end

def print_occurrences(output):                              # function to print the answer
    print(' '.join(map(str, output)))                       # print all positions in one line with spaces

def poly_hash(s, p, x):                                     # helper function that gives the hash of a string
    ans = 0                                                 # start the hash value at 0
    for c in reversed(s):                                   # go through the letters from the end
        ans = (ans * x + ord(c)) % p                        # update the hash with this letter
    return ans                                              # give back the hash

def get_occurrences(pattern, text):                         # function that finds all places of the pattern
    p = 1000000007                                          # big prime number used in the hash
    x = 263                                                 # x value used in the hash
    n = len(text)                                           # length of the text
    m = len(pattern)                                        # length of the pattern
    if m > n:                                               # pattern is longer than the text
        return []                                           # so it can never match, return empty list
    result = []                                             # list to keep the positions we find
    pattern_hash = poly_hash(pattern, p, x)                 # hash of the pattern
    h = [0] * (n - m + 1)                                   # list to keep the hash of every part of the text
    h[n - m] = poly_hash(text[n - m:], p, x)                # hash of the last part of the text
    y = pow(x, m, p)                                        # x to the power m, we need it to remove a letter
    for i in range(n - m - 1, -1, -1):                      # go from the back to the front
        h[i] = (x * h[i + 1] + ord(text[i]) - y * ord(text[i + m])) % p  # new hash from the next hash
    for i in range(n - m + 1):                              # check every position in the text
        if h[i] != pattern_hash:                            # if the hashes are different
            continue                                        # it cannot match, skip it
        if text[i:i + m] == pattern:                        # hashes are same, so compare the real letters
            result.append(i)                                # it is a real match, save the position
    return result                                           # give back all the positions

if __name__ == '__main__':                                  # run only when this file is started directly
    print_occurrences(get_occurrences(*read_input()))       # read input, find the positions, print them