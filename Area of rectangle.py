class Rectangle():
    def __init__(self,l,w):
        self.length = l
        self.width = w
    def rectangle_area(self):
        return self.length*self.width

    
newRectangle = Rectangle(12,10)
print("Dimesion of rectangle -length of rectangle:%d,width of rectagle:%d"% (newRectangle.length, newRectangle.width))
print("area of rectagle:",newRectangle.rectangle_area())