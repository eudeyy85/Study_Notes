# python3


def build_heap(data):
    """Build a min-heap from ``data`` inplace.

    Returns a sequence of swaps performed by the algorithm.
    """
    swaps = []          # an empty list to remember every swap we do
    n = len(data)       # n is how many numbers are in the list

    def sift_down(i):   # moves the number at position i down until it is in the right place
        while True:     # keep repeating until we say stop
            smallest = i          # assume the number at i is the smallest
            left = 2 * i + 1      # position of the left child
            right = 2 * i + 2     # position of the right child

            # if the left child exists AND is smaller than the current smallest
            if left < n and data[left] < data[smallest]:
                smallest = left   # then the left child is the new smallest

            # if the right child exists AND is smaller than the current smallest
            if right < n and data[right] < data[smallest]:
                smallest = right  # then the right child is the new smallest

            # if the number at i is already the smallest, it is in the right place
            if smallest == i:
                break             # so stop

            swaps.append((i, smallest))                     # write down the swap we are about to do
            data[i], data[smallest] = data[smallest], data[i]  # swap the two numbers
            i = smallest          # follow the number down to its new position, then repeat

    # start from the last node that has children, and go back to the root (position 0)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(i)    # fix this node so it is smaller than its children

    return swaps        # give back the list of all swaps


def main():
    n = int(input())                        # read how many numbers there are
    data = list(map(int, input().split()))  # read the numbers and turn them into integers
    assert len(data) == n                   # check we really got n numbers

    swaps = build_heap(data)                # build the heap and get the swaps

    print(len(swaps))                       # print how many swaps we did
    for i, j in swaps:                      # go through each swap
        print(i, j)                         # print the two positions that were swapped


if __name__ == "__main__":
    main()                                  # run main() only when this file is run directly
    