#python3
import sys                                               

class StackWithMax():      # a stack that can also return its max fast
    def __init__(self):        # runs when a new stack is created
        self.__stack = []       # main stack holding all pushed values
        self.__max_stack = []    # __max_stack[i] = max of __stack[0..i]

    def Push(self, a):     # add value a to the stack
        self.__stack.append(a)      # put a on top of the main stack
        if self.__max_stack:    # is there already a max recorded?
            self.__max_stack.append(max(a, self.__max_stack[-1]))  # store the bigger of a and the old max
        else:     # this is the first element
            self.__max_stack.append(a)   # it is the max so far

    def Pop(self):     # remove the top value
        assert(len(self.__stack))     # make sure the stack is not empty
        self.__stack.pop()      # remove top of the main stack
        self.__max_stack.pop()     # remove its matching max entry

    def Max(self):     # return the current maximum
        assert(len(self.__stack))      # make sure the stack is not empty
        return self.__max_stack[-1]      # top of the max stack is the max, O(1)


if __name__ == '__main__':       # run only when this file is executed directly
    stack = StackWithMax()       # create an empty stack

    num_queries = int(sys.stdin.readline())      # read how many queries follow
    for _ in range(num_queries):     # repeat once per query
        query = sys.stdin.readline().split()      # read a line and split it, e.g. ["push", "5"]

        if query[0] == "push":    # query is a push
            stack.Push(int(query[1]))    # convert the number and push it
        elif query[0] == "pop":    # query is a pop
            stack.Pop()      # remove the top value
        elif query[0] == "max":    # query asks for the maximum
            print(stack.Max())     # print the current max
        else:    # any other query is invalid
            assert(0)     # stop with an error