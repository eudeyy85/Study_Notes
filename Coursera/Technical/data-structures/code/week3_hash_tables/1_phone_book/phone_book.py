# python3                                                # tells us this is python 3 code

class Query:                                             # class to hold one query
    def __init__(self, query):                           # runs when we make a new Query
        self.type = query[0]                             # first word is add, del or find
        self.number = int(query[1])                      # second word is the phone number as int
        if self.type == 'add':                           # only add queries have a name
            self.name = query[2]                         # third word is the name

def read_queries():                                      # function to read all the queries
    n = int(input())                                     # first line is how many queries
    return [Query(input().split()) for i in range(n)]    # read each line and make a Query from it

def write_responses(result):                             # function to print all the answers
    print('\n'.join(result))                             # print each answer on its own line

def process_queries(queries):                            # function that handles all the queries
    result = []                                          # list to keep the answers of find queries
    contacts = {}                                        # dictionary: number is key, name is value
    for cur_query in queries:                            # go through the queries one by one
        if cur_query.type == 'add':                      # if the query is add
            contacts[cur_query.number] = cur_query.name  # save the name, this also replaces an old name
        elif cur_query.type == 'del':                    # if the query is del
            contacts.pop(cur_query.number, None)         # remove the number, do nothing if missing
        else:                                            # otherwise the query is find
            result.append(contacts.get(cur_query.number, 'not found'))  # add the name, or 'not found'
    return result                                        # give back all the answers

if __name__ == '__main__':                               # run only when this file is started directly
    write_responses(process_queries(read_queries()))     # read queries, process them, print answers