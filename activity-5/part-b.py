def compose(f, g):
    return lambda x: f(g(x))

def add5(x): return x + 5
def double(x): return x * 2

print("compose(add5, double)(3) =", compose(add5, double)(3))  