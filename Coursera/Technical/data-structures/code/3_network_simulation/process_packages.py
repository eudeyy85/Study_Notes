# python3

from collections import namedtuple, deque

Request = namedtuple("Request", ["arrived_at", "time_to_process"])
Response = namedtuple("Response", ["was_dropped", "started_at"])


class Buffer:
    def __init__(self, size):
        self.size = size      # max number of packets the buffer can hold
        self.finish_time = deque()    # finish times of packets still in the buffer

    def process(self, request):
        while self.finish_time and self.finish_time[0] <= request.arrived_at:  # oldest packet already finished?
            self.finish_time.popleft()   # remove it, it freed up space

        if len(self.finish_time) == self.size:    # buffer is full
            return Response(True, -1)     # drop the packet

        if self.finish_time:    # processor is still busy with earlier packets
            started_at = self.finish_time[-1]     # start when the last packet finishes
        else:      # buffer is empty
            started_at = request.arrived_at       # start right when the packet arrives

        self.finish_time.append(started_at + request.time_to_process)  # store when this packet will finish
        return Response(False, started_at)    # packet accepted, report its start time


def process_requests(requests, buffer):
    responses = []      # one response per request
    for request in requests:      # handle packets in arrival order
        responses.append(buffer.process(request))
    return responses


def main():
    buffer_size, n_requests = map(int, input().split())     # buffer capacity and number of packets
    requests = []
    for _ in range(n_requests):     # read each packet
        arrived_at, time_to_process = map(int, input().split())
        requests.append(Request(arrived_at, time_to_process))

    buffer = Buffer(buffer_size)    # create the network buffer
    responses = process_requests(requests, buffer)    # simulate all packets

    for response in responses:      # print start time, or -1 if dropped
        print(response.started_at if not response.was_dropped else -1)


if __name__ == "__main__":
    main()