# python3

from collections import deque


def max_sliding_window(sequence, m):
    maximums = []       # max of each window goes here
    dq = deque()       # stores indices; values at these indices are in decreasing order

    for i in range(len(sequence)):      # go through every element
        while dq and dq[0] <= i - m:     # front index is outside the current window?
            dq.popleft()   # remove it

        while dq and sequence[dq[-1]] <= sequence[i]:    # back elements are smaller than or equal to the new one
            dq.pop()    # they can never be a maximum, so remove them

        dq.append(i)    # add the current index at the back

        if i >= m - 1:     # the first full window is complete
            maximums.append(sequence[dq[0]])      # front of deque is the max of this window

    return maximums


if __name__ == '__main__':
    n = int(input())      # number of elements
    input_sequence = [int(i) for i in input().split()]   # the sequence
    assert len(input_sequence) == n
    window_size = int(input())     # window size m

    print(*max_sliding_window(input_sequence, window_size))  # print all window maximums on one line