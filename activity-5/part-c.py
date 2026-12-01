def make_counter(start, step):
    current = start
    def counter():
        nonlocal current
        current += step
        return current
    return counter

c = make_counter(10, 5)
print(c(), c())          
d = make_counter(0, 1)
print(d(), d())          
print(c())    