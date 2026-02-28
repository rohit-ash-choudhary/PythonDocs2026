squares=[x**2 for x in range(10)]
"""for i in range(10):
    squares.append(i*i)
"""
print(squares)

set=[(x,y) for x in [1,2,3] for y in [3,4,6] if x!=y]
print(set)
