# python3

from collections import namedtuple

Bracket = namedtuple("Bracket", ["char", "position"])


def are_matching(left, right):
    return (left + right) in ["()", "[]", "{}"]       # True if the pair is (), [] or {}


def find_mismatch(text):
    opening_brackets_stack = []       # holds opening brackets not yet matched
    for i, next in enumerate(text):       # i = index, next = current character
        if next in "([{":
            opening_brackets_stack.append(Bracket(next, i + 1))  # push it with its 1-based position

        if next in ")]}":
            if not opening_brackets_stack:       # closing bracket but nothing to match
                return i + 1      # this closing bracket is the mismatch
            top = opening_brackets_stack.pop()         # take the most recent opening bracket
            if not are_matching(top.char, next):     # the pair does not match
                return i + 1     # this closing bracket is the mismatch

    if opening_brackets_stack:       # some opening brackets never got closed
        return opening_brackets_stack[0].position     # the earliest one (bottom of the stack)
    return -1     # everything matched, no mismatch


def main():
    text = input()    # read the whole line of code
    mismatch = find_mismatch(text)      # get the mismatch position or -1
    if mismatch == -1:      # no mismatch found
        print("Success")
    else:
        print(mismatch)     # print the 1-based position


if __name__ == "__main__":
    main()