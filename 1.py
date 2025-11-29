class A:
    def __init__(self,a):
        self.a = a
    def __lt__(self, other):
        if (self.a < other.a):
            return "Obj 1 is less than Obj 2"
        else:
            return "Obj 1 is not less than Obj 2"   
    def __eq__(self, value):
        if (self.a == value.a):
            return "Obj 1 is equal to Obj 2"
        else:
            return "Obj 1 is not equal to Obj 2"
obj1 = A(5)
obj2 = A(10)    
print(obj1 < obj2)  # Calls __it__ method
print(obj1 == obj2) # Calls __eq__ method