from itertools import cycle

def speed(path, stops, times):
    path = iter(path)
    times = iter(times)
    cyclestops = cycle(stops)
    count = 0
    stop = next(cyclestops)
    dist = 0
    for i in path:
        dist += i
        count += 1
        if count == stop:
            t = next(times)
            yield dist/t
            dist = 0
            count = 0
            stop = next(cyclestops)
    if dist:
        t = next(times)
        yield dist/t
