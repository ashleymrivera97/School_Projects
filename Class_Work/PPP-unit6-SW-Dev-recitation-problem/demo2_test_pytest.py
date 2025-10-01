import pytest 

def add(a,b):
    return a+b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

# write test functions to use with pytest
def test_add_zero():
    assert add(1, 0) == 1

def test_divide_by_zero():
    with pytest.raises(ValueError): # this line makes sure that our function actually catches the error
        divide(3, 0) # if you comment out the raise ValueError in the divide() function, this will fail