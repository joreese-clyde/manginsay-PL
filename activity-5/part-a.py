total = 100

def shadow():
    total = 5          
    total += 1
    print("inside shadow(), local total:", total)

def outer():
    count = 0
    def inner():
        nonlocal count  
        count += 1
    inner()
    inner()
    print("outer() count after two inner() calls:", count)

print("global total before:", total)
shadow()
print("global total after shadow():", total)
outer()