class Stack:
    def __init__(s,l,b):
        s.l = l
        s.b = b

    def area(s):
        area = s.l*s.b
        return area
    
s = Stack(10,20)
print(s.area())
        