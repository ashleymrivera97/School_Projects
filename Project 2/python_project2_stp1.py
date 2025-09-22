# task 1: In TODO 1, your task is to complete the body of the time_color function. 
# The function has the time parameter that expects an int corresponding to the time 
# (in seconds) that is remaining in the game.

def time_color(time):
    if time > 10:
        return 'black'
    elif time > 5 and time <= 10:
        return 'orange'
    else:
        return 'red'

# Assert statements to check validity of code
'''assert time_color(25) == 'black'
assert time_color(10) == 'orange'
assert time_color(6) == 'orange'
assert time_color(5) == 'red'
assert time_color(3) == 'red'
assert time_color(-100) == 'red'''

COLORS = ["red", "orange", "blue", "green", "yellow", "pink", "black", "gray",
          "purple"]

def is_correct(bg_color, text_color, text, input_color, mode):
    neither_list = [bg_color, text_color, text]
    if mode == 'Background Color':
        if bg_color == input_color:
            return True
        else:
            return False
    elif mode == 'Text Color':
        if text_color == input_color:
            return True
        else:
            return False
    elif mode == 'Text':
        if text == input_color:
            return True
        else:
            return False
    else:
        if input_color not in neither_list and input_color in COLORS:
            return True
        else:
            return False

# Assert statements to check validity of your code
'''assert is_correct('black', 'red', 'blue', 'blue', 'Background Color') == False
assert is_correct('black', 'red', 'blue', 'black', 'Background Color') == True
assert is_correct('black', 'red', 'blue', 'red', 'Text Color') == True
assert is_correct('black', 'red', 'blue', 'blue', 'Text Color') == False
assert is_correct('black', 'red', 'blue', 'pink', 'Text') == False
assert is_correct('black', 'red', 'blue', 'red', 'Text') == False
assert is_correct('black', 'red', 'blue', 'red', 'Neither') == False
assert is_correct('black', 'red', 'blue', 'pink', 'Neither') == True'''

# TODO 1: Place your code for `pretty_print_int` here
def pretty_print_int(number):

    num_str = str(abs(number))
    str_length = len(num_str)

    if number < 0 and len(num_str) < 5:
        return num_str
    elif len(num_str) < 4:
        return num_str
    
    for i in range(str_length - 1, -1, -1):
        if i % 3 != 0:
            continue
        else:
            if i == 0:
                continue
            else:
                num_str = num_str[:-i] + ',' + num_str[-i:]

    if number < 0:
        return '-' + num_str
    
    return num_str
    
def pretty_print_dollars(number):

    cents = f'{number:.2f}'[-3:]
    num_str = pretty_print_int(int(number))

    if number < 0:
        return '-$' + num_str[1:] + cents
    else:
        return '$' + num_str + cents
    
def make_field(content, length):
    content_str = str(content)

    if len(content_str) <= length - 2:
        space = len(content_str) + (length - len(content_str) - 1)
        return '|' + content_str.rjust(space) + ' |'
    else:
        return '| ' + content_str[:length-2] + ' |'
    
def make_line(n):
    return '+' + '-'*n + '+'

sample = make_field('$1,000,000.00',15)
print(sample)
print(make_line(15))
    


        