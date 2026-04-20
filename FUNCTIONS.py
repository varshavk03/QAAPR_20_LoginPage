global a;
a=100;
def sub():
    m=10
    n=0
    o=m-n
    print(o)
    print(m)
    print(n)
    print(a)

sub()

def add(a, b):
    return a + b

def add1(c, d):
    x=c + d

print(add(10, 20))
print(add1(20, 20))
add1(20, 20)

def add(a, b):
    print(a + b)   # just prints, no return

add(60, 20)   # prints 30
       # shows None