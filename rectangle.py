class Rectangle():
    def __init__(self,w,l):
        self.width  = w
        self.length = l
    def rectangle_area(self):
        return self.width * self.length
    
new_rectangle = Rectangle(12,10)
print("dimensions of rectangle - length: %d, width: %d" % (new_rectangle.length, new_rectangle.width))
print("Area of rectangle is : " , new_rectangle.rectangle_area())

