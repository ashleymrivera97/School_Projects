from math import pi
from math import sqrt
from utils import validate_non_empty_string, validate_positive_number

class GeometricShape():

    def __init__(self, name):
        if validate_non_empty_string(name) == None:
            self.__name = name

    def __repr__(self):
        return f'GeometricShape(name={self.__name})'
    
    def __eq__(self, other):
        if type(other) != type(self):
            return False
        elif self.__name == other.__name:
            return True
        else:
            return False

    def get_name(self):
        return self.__name
    
    def set_name(self, name):
        if validate_non_empty_string(name) == None:
            self.__name = name


class Rectangle(GeometricShape):

    def __init__(self, length, width):
        if validate_positive_number(length) == None and validate_positive_number(width) == None:
            super().__init__('Rectangle')
            self.__length = length
            self.__width = width

    def __repr__(self):
        return f'Rectangle(a={self.__length}, b={self.__width})'
    
    def __eq__(self, other):
        if type(self) != type(other):
            return False
        elif self.__length == other.__length and self.__width == other.__width:
            return True
        else:
            return False
    
    def get_length(self):
        return self.__length
    
    def get_width(self):
        return self.__width
    
    def set_length(self, length):
        if validate_positive_number(length) == None:
            self.__length = length

    def set_width(self, width):
        if validate_positive_number(width) == None:
            self.__width = width
    
    def get_perimeter(self):
        return 2 * self.__length + 2 * self.__width
    
    def get_area(self):
        return self.__length * self.__width

class Square(Rectangle):

    def __init__(self, side):
        super().__init__(side, side)
        self.set_name('Square')

    def __repr__(self):
        return f'Square(a={self.get_side()})'
    
    def __eq__(self, other):
        if type(self) != type(other):
            return False
        elif self.get_side() == other.get_side():
            return True
        else:
            return False
    
    def get_side(self):
        return self.get_length()
    
    def set_side(self, side):
        self.set_length(side)
        self.set_width(side)


class Ellipse(GeometricShape):

    def __init__(self, semi_major_axis, semi_minor_axis):
        if validate_positive_number(semi_major_axis) == None and validate_positive_number(semi_minor_axis) == None:
            super().__init__('Ellipse')
            self.__semi_major_axis = semi_major_axis
            self.__semi_minor_axis = semi_minor_axis

    def __repr__(self):
        return f'Ellipse(r1={self.__semi_major_axis}, r2={self.__semi_minor_axis})'
    
    def __eq__(self, other):
        if type(self) != type(other):
            return False
        elif self.__semi_major_axis == other.__semi_major_axis and self.__semi_minor_axis == other.__semi_minor_axis:
            return True
        else:
            return False
    
    def get_semi_major_axis(self):
        return self.__semi_major_axis
    
    def get_semi_minor_axis(self):
        return self.__semi_minor_axis
    
    def set_semi_major_axis(self, semi_major_axis):
        if validate_positive_number(semi_major_axis) == None:
            self.__semi_major_axis = semi_major_axis

    def set_semi_minor_axis(self, semi_minor_axis):
        if validate_positive_number(semi_minor_axis) == None:
            self.__semi_minor_axis = semi_minor_axis

    def get_perimeter(self):
        perimeter = pi * (3 * (self.__semi_major_axis + self.__semi_minor_axis) 
                  - sqrt((3 * self.__semi_major_axis + self.__semi_minor_axis) 
                         * (self.__semi_major_axis + 3 * self.__semi_minor_axis)))
        return perimeter
    
    def get_area(self):
        area = self.__semi_major_axis * self.__semi_minor_axis * pi
        return area
    
class Circle(Ellipse):

    def __init__(self, radius):
        super().__init__(radius, radius)
        self.set_name('Circle')

    def __repr__(self):
        return f'Circle(r={self.get_semi_major_axis()})'
    
    def __eq__(self, other):
        if type(other) != type(self):
            return False 
        elif self.get_radius() == other.get_radius():
            return True
        else:
            return False

    def get_radius(self):
        return self.get_semi_major_axis()
    
    def set_radius(self, radius):
        self.set_semi_major_axis(radius)
        self.set_semi_minor_axis(radius)

class ComplexShape(GeometricShape):
    def __init__(self, base, holes):
        super().__init__('ComplexShape')

        self.__base = base
        self.__holes = holes

    def __repr__(self):
        return f'ComplexShape({self.__base.get_name()} with {len(self.__holes)} holes)'
    
    def get_base(self):
        return self.__base
    
    def set_base(self, base):
        self.__base = base
    
    def get_holes(self):
        return self.__holes
    
    def set_holes(self, holes):
        self.__holes = holes

    def add_hole(self, hole):
        self.__holes.append(hole)
    
    def remove_hole(self, hole):
        loc = self.__holes.index(hole)
        del self.__holes[loc]

    def get_area(self):
        base_area = self.__base.get_area()
        holes_area = 0
        for hole in self.__holes:
            area = hole.get_area()
            holes_area += area
        complex_shape_area = base_area - holes_area
        return complex_shape_area
    
    def get_edge_length(self):
        base_perimeter = self.__base.get_perimeter()
        holes_perimeter = 0
        for hole in self.__holes:
            perimeter = hole.get_perimeter()
            holes_perimeter += perimeter
        complex_shape_perimeter = base_perimeter + holes_perimeter
        return complex_shape_perimeter


if __name__ == '__main__':

    circle2 = Circle(10)
    circle = None
    square = Square(3)
    print(square)
    



    