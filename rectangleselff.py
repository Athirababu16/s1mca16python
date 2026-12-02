class Rectangle:
    def __init__(self,l,w):
        self.__length=l
        self.__width=w
    def area(self):
        return self.__length*self.__width
    def __lt__(self,other):
        return self.area()<other.area()
r1=Rectangle(5,4)
r2=Rectangle(6,5)
if r1<r2:
    print("Rectangle 1 is smaller")
else:
    print("Rectangle 2 is smaller")
    
