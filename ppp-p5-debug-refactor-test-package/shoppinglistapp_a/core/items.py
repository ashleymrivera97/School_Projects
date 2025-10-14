"""This provides logic behind Items and ItemPool classes"""
import math
import random

from shoppinglistapp.core.errors import (
    InvalidItemPriceError,
    InvalidItemNameError,
    InvalidItemPoolError,
    DuplicateItemError,
    NonExistingItemError,
)


class Item:
    """Logic for Item"""
    def __init__(self, name, price):
        if not isinstance(name, str) or not name:
            raise InvalidItemNameError(name)
        self.name = name

        if not isinstance(price, (float, int)) or not price > 0:
            raise InvalidItemPriceError(price)

        self.price = round(price, 2)

    def get_order(self):
        """Gets the order of each item for further logic"""
        return math.floor(round(math.log(self.price, 10), 10))

    def get_price_str(self, quantity=None, hide_price=False, order=None):
        """function returns the price as string"""
        # price
        if order is None:
            order = self.get_order()
        prc_str = "${:0" + str(order + 4) + ".2f}"
        prc_str = prc_str.format(self.price * (quantity or 1))
        if hide_price:
            prc_str = f'${"?" * (order + 1)}.??'

        return prc_str

    def get_list_item_str(self, quantity=None, leading_dash=True):
        """function returns an item from the shopping list"""
        # quantity
        if quantity is None:
            qnt_str = ""
        else:
            qnt_str = f" ({quantity}x)"

        dash = ""
        if leading_dash:
            dash = "- "
        return f"{dash}{self.name}{qnt_str}"

    def __repr__(self):
        """reformats representation of an Item"""
        return f"Item({self.name}, {self.price})"

    def __eq__(self, other):
        """redefines comparison logic for Item"""
        return (
            isinstance(other, Item)
            and self.name == other.name
            and self.price == other.price
        )


class ItemPool:
    """Logic for item pools"""
    def __init__(self, items=None):
        if not items:
            items = {}
        if not isinstance(items, dict):
            raise InvalidItemPoolError()
        for key, val in items.items():
            if not isinstance(key, str) or not isinstance(val, Item):
                raise InvalidItemPoolError()
        self.items = items

    def add_item(self, item):
        """Adds item to list"""
        if not isinstance(item, Item):
            raise InvalidItemPoolError()
        if item.name in self.items:
            raise DuplicateItemError()
        self.items[item.name] = item

    def remove_item(self, item_name):
        """removes item from list"""
        if item_name not in self.items:
            raise NonExistingItemError(item_name)
        del self.items[item_name]

    def get_size(self):
        """gets length of list"""
        return len(self.items)

    def sample_items(self, sample_size):
        """not sure what this does"""
        return random.sample(
            list(self.items.values()), min(sample_size, len(self.items))
        )

    def __repr__(self):
        """reformats representation of ItemPool"""
        return f"ItemPool({self.items})"

    def __eq__(self, other):
        """redefines comparison logic for ItemPool"""
        return isinstance(other, ItemPool) and self.items == other.items
