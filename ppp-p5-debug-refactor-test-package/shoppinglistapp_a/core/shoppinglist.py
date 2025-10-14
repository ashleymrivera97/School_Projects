"""This is the ShoppingList class"""
import random

from shoppinglistapp.core.errors import InvalidShoppingListSizeError


class ShoppingList:
    """Provides logic for ShoppingList objects"""
    def __init__(self, size=None, quantities=None, item_pool=None):
        self.list = []
        if item_pool is not None:
            self.refresh(item_pool, size, quantities)

    def refresh(self, item_pool, size=None, quantities=None):
        """Provides random list of Items?"""
        if size is None:
            size = random.randint(1, item_pool.get_size())
        if not isinstance(size, int) or size < 1:
            raise ValueError()
        if size > item_pool.get_size():
            raise InvalidShoppingListSizeError()
        if quantities is None:
            quantities = random.choices(range(1, 10), k=size)
        if not isinstance(quantities, list):
            raise ValueError()
        for elem in quantities:
            if not isinstance(elem, int) or elem < 1:
                raise ValueError()
        if len(quantities) < size:
            quantities = quantities + [1] * (size - len(quantities))
        if len(quantities) > size:
            quantities = quantities[:size]
        items_list = item_pool.sample_items(size)
        self.list = list(zip(items_list, quantities))

    def get_total_price(self):
        """Calculates total price of items in ShoppingList"""
        return round(sum(item.price * qnt for item, qnt in self.list), 2)

    def get_item_price(self, i):
        """Grabs price from Item object"""
        return round(self.list[i][0].price * self.list[i][1], 2)

    def __len__(self):
        """Redefines len to get length of list"""
        return len(self.list)
