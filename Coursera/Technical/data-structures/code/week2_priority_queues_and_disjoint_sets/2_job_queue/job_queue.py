# python3

import heapq                                     # heapq gives us a ready-made min-heap
from collections import namedtuple

AssignedJob = namedtuple("AssignedJob", ["worker", "started_at"])


def assign_jobs(n_workers, jobs):
    result = []                                  # will store (worker, start time) for every job

    # the heap holds pairs (time when worker is free, worker number)
    # at the start, every worker is free at time 0
    heap = [(0, w) for w in range(n_workers)]    # this list is already a valid heap because it is sorted
    heapq.heapify(heap)                          # make sure it is a heap (safe to call anyway)

    for job in jobs:                             # go through the jobs in the given order
        free_time, worker = heapq.heappop(heap)  # take the worker who is free the earliest
                                                 # if two workers are free at the same time, the smaller number wins
        result.append(AssignedJob(worker, free_time))   # this job starts at the time that worker became free
        heapq.heappush(heap, (free_time + job, worker)) # put the worker back, now free after finishing this job

    return result                                # give back the list of assigned jobs


def main():
    n_workers, n_jobs = map(int, input().split())   # read number of workers and number of jobs
    jobs = list(map(int, input().split()))          # read how long each job takes
    assert len(jobs) == n_jobs                      # check we got the right number of jobs

    assigned_jobs = assign_jobs(n_workers, jobs)    # do the assignment

    for job in assigned_jobs:                       # go through each assigned job
        print(job.worker, job.started_at)           # print the worker number and the start time


if __name__ == "__main__":
    main()                                          # run main() only when this file is run directly