
def count_vowels():
    user_input = input('Enter or phrase or exit: ')
    counter = 0
    while user_input != 'exit':
        
        vowels = 'aeiou'
        for v in user_input:
            if v in vowels:
                user_input = user_input.replace(v,'_')
                count += 1
        
        print(user_input)
        print(count)
        user_input = input('Enter or phrase or exit: ')

def is_isogram():
    pass

text = "Hello, welcome to the Python tutorial, Python is great!"
index1 = text.rfind("Python")
print(f"Last occurrence of 'Python': {index1}")

'''The nth word must contain the nth letter of the alphabet. 
For example, the following sentences conform to the rule:
A bear can discover precious food disguised beneath ice.
Any butcher certainly needs meat freezer.


The following sentence does not follow the rule:
A beautifully crafted diamond necklace for girl was gifted by the groomd.
(Here the rule is violated in the 8th word)'''

