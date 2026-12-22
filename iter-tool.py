import itertools
a = [3,4,5,6,7,8,9]

r = itertools.accumulate(a)
print(list(r))  # Output: [3, 7, 12, 18, 25, 33, 42]
it = itertools.chain(a, [10, 11, 12])
print(list(it))  # Output: [3, 4, 5, 6