# python3                                                   # tells us this is python 3 code


class Query:                                                # class to hold one query

    def __init__(self, query):                              # runs when we make a new Query
        self.type = query[0]                                # first word is add, del, find or check
        if self.type == 'check':                            # check query has a bucket number
            self.ind = int(query[1])                        # second word is the bucket number as int
        else:                                               # add, del and find have a string
            self.s = query[1]                               # second word is the string


class QueryProcessor:                                       # class that handles all the queries
    _multiplier = 263                                       # x value used in the hash function
    _prime = 1000000007                                     # big prime number p used in the hash function

    def __init__(self, bucket_count):                       # runs when we make a new QueryProcessor
        self.bucket_count = bucket_count                    # save how many buckets we have
        # store strings in buckets, one list (chain) for each hash value
        self.elems = [[] for _ in range(bucket_count)]      # make an empty chain for every bucket

    def _hash_func(self, s):                                # function that gives the bucket of a string
        ans = 0                                             # start the hash value at 0
        for c in reversed(s):                               # go through the letters from the end
            ans = (ans * self._multiplier + ord(c)) % self._prime  # update the hash with this letter
        return ans % self.bucket_count                      # make it fit in the number of buckets

    def write_search_result(self, was_found):               # function to print the find answer
        print('yes' if was_found else 'no')                 # print yes if found, otherwise no

    def write_chain(self, chain):                           # function to print one chain
        print(' '.join(chain))                              # print all strings in one line with spaces

    def read_query(self):                                   # function to read one query
        return Query(input().split())                       # read a line and make a Query from it

    def process_query(self, query):                         # function that handles one query
        if query.type == "check":                           # if the query is check
            # use reverse order, because we append strings to the end
            self.write_chain(reversed(self.elems[query.ind]))  # print only that bucket, newest first
        else:                                               # for add, del and find
            chain = self.elems[self._hash_func(query.s)]    # get the chain where this string belongs
            found = query.s in chain                        # check if the string is in that chain
            if query.type == 'find':                        # if the query is find
                self.write_search_result(found)             # print yes or no
            elif query.type == 'add':                       # if the query is add
                if not found:                               # only add if it is not already there
                    chain.append(query.s)                   # put the string at the end of the chain
            else:                                           # otherwise the query is del
                if found:                                   # only delete if the string exists
                    chain.remove(query.s)                   # remove the string from the chain

    def process_queries(self):                              # function that handles all the queries
        n = int(input())                                    # first line is how many queries
        for i in range(n):                                  # go through the queries one by one
            self.process_query(self.read_query())           # read one query and process it

if __name__ == '__main__':                                  # run only when this file is started directly
    bucket_count = int(input())                             # first line is the number of buckets
    proc = QueryProcessor(bucket_count)                     # make the processor with that many buckets
    proc.process_queries()                                  # read and process all the queries