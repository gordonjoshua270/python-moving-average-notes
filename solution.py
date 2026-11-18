import itertools

def averages(items, width):
    if width <= 0:
        raise ValueError('width must be positive')
    prefix = [0] + list(itertools.accumulate(items))
    return [(prefix[i+width]-prefix[i])/width for i in range(len(items)-width+1)]

def solve(value):
    return averages(value["items"], value["width"])
