# python3


class Database:
    def __init__(self, row_counts):
        self.row_counts = row_counts              # number of rows in each table (kept up to date at the root of each group)
        self.max_row_count = max(row_counts)      # the biggest table size so far
        n_tables = len(row_counts)                # how many tables there are
        self.ranks = [1] * n_tables               # rank = rough height of each group tree, starts at 1
        self.parents = list(range(n_tables))      # at the start, every table is its own parent (its own group)

    def merge(self, src, dst):
        src_parent = self.get_parent(src)         # find the root of the group that src belongs to
        dst_parent = self.get_parent(dst)         # find the root of the group that dst belongs to

        if src_parent == dst_parent:              # if both have the same root, they are already merged
            return False                          # so there is nothing to do

        # union by rank: attach the shorter tree under the taller tree
        if self.ranks[src_parent] > self.ranks[dst_parent]:
            self.parents[dst_parent] = src_parent                       # dst group goes under src group
            self.row_counts[src_parent] += self.row_counts[dst_parent]  # add the rows of dst group to the new root
            new_root = src_parent                                       # remember which root is the new one
        else:
            self.parents[src_parent] = dst_parent                       # src group goes under dst group
            self.row_counts[dst_parent] += self.row_counts[src_parent]  # add the rows of src group to the new root
            if self.ranks[src_parent] == self.ranks[dst_parent]:        # if both trees had the same height
                self.ranks[dst_parent] += 1                             # the new tree is one level taller
            new_root = dst_parent                                       # remember which root is the new one

        # update the biggest table size if the merged table is bigger
        self.max_row_count = max(self.max_row_count, self.row_counts[new_root])
        return True                               # a merge really happened

    def get_parent(self, table):
        root = table                              # start from the given table
        while self.parents[root] != root:         # keep going up until we reach a root (a table that is its own parent)
            root = self.parents[root]             # move one step up
        # path compression: make every table on the way point straight to the root
        while self.parents[table] != root:        # walk the path again
            next_table = self.parents[table]      # remember the next table up
            self.parents[table] = root            # point this table directly to the root
            table = next_table                    # move to the next table
        return root                               # give back the root


def main():
    n_tables, n_queries = map(int, input().split())    # read number of tables and number of merge queries
    counts = list(map(int, input().split()))           # read the row count of each table
    assert len(counts) == n_tables                     # check we got the right number of counts
    db = Database(counts)                              # create the database
    for i in range(n_queries):                         # go through each query
        dst, src = map(int, input().split())           # read destination and source (they start from 1)
        db.merge(dst - 1, src - 1)                     # subtract 1 because our lists start from 0
        print(db.max_row_count)                        # print the biggest table size after this merge


if __name__ == "__main__":
    main()                                             # run main() only when this file is run directly
    