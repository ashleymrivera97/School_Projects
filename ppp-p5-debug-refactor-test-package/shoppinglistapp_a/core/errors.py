"""This module defines error-handling found within the app"""


class InvalidItemNameError(Exception):
    """This class checks if item name is of correct type for input"""
    def __init__(self, item):
        if not isinstance(item, str):
            super().__init__(f'Item name must be a string (not {type(item)}).')
        else:
            super().__init__('Item name string cannot be empty.')


class InvalidItemPriceError(Exception):
    """This class checks if price is of correct type and/or if parsable"""
    def __init__(self, price):
        super().__init__(f'The price argument ("{price}") does not '
                         f'appear to be any of the following: float, '
                         f'an integer, or a string that can be parsed '
                         f'to a non-negative float.')


class InvalidItemPoolError(Exception):
    """"This class checks if item pool is of correct type as well as entries"""
    def __init__(self):
        super().__init__('ItemsPool needs to be set as a dictionary '
                         'with non-empty strings as keys and Item '
                         'instances as values.')


class NonExistingItemError(Exception):
    """This class checks if the provided item is in the item pool"""
    def __init__(self, item_name):
        super().__init__(f'Item named "{item_name}" is not present '
                         f'in the item pool.')


class DuplicateItemError(Exception):
    """This class checks if an item already exists in item pool"""
    def __init__(self):
        super().__init__('Duplicate!')


class InvalidShoppingListSizeError(Exception):
    """Not really sure what this does tbh"""
    def __init__(self):
        super().__init__('Invalid List Size!')
