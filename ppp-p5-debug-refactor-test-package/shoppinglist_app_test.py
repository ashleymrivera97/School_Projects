import math

import pytest

from shoppinglistapp.core.items import Item, ItemPool
from shoppinglistapp.core.appengine import AppEngine
from shoppinglistapp.core.shoppinglist import ShoppingList
from shoppinglistapp.core.errors import (
    InvalidItemPriceError,
    InvalidItemNameError,
    InvalidItemPoolError,
    DuplicateItemError,
    NonExistingItemError,
    InvalidShoppingListSizeError
)
from shoppinglistapp.app_cli import AppCLI

"""Item Class Tests"""
def test_valid_item_init():
    item = Item('bread', 3.25)
    assert item.name == 'bread'
    assert math.isclose(item.price, 3.25)
    

def test_invalid_item_init():
    with pytest.raises(InvalidItemNameError):
        Item('', 3.25)
    with pytest.raises(InvalidItemNameError):
        Item(9, 3.25)
    with pytest.raises(InvalidItemPriceError):
        Item('bread', -3.25)


def test_item_get_order():
    item = Item('bread', 3.25)
    assert item.get_order() == 0
    item.price = 1000.0
    assert item.get_order() == 3
    
    
def test_item_get_list_item_str():
    item = Item('bread', 3.25)
    assert item.get_list_item_str() == '- bread'
    assert item.get_list_item_str(quantity=2) == '- bread (2x)'
    assert item.get_list_item_str(
        quantity=2, leading_dash=True) == '- bread (2x)'

    
def test_item_get_price_str():
    item = Item('bread', 3.25)
    assert item.get_price_str() == '$3.25'
    assert item.get_price_str(hide_price=True) == '$?.??'
    assert item.get_price_str(order=3) == '$0003.25'
    
    
def test_item_repr():
    item = Item('bread', 3.25)
    assert repr(item) == 'Item(bread, 3.25)'
    
def test_item_eq():
    item1 = Item('bread', 3.25)
    item2 = Item('bread', 3.25)
    item3 = Item('butter', 4.10)
    assert item1 == item2
    assert item1 != item3

"""ItemPool Class Tests"""
def test_invalid_item_pool_init():
    with pytest.raises(InvalidItemPoolError):
        ItemPool(3.25)

    with pytest.raises(InvalidItemPoolError):
        ItemPool({67: Item('Macbook', 1999.99), 'Milk': Item('Milk', 4.25)})

def test_add_item():
    item2 = Item("Macbook", 1999.99)
    ip = ItemPool()
    ip.add_item(item2)
    assert item2.name in ip.items

    with pytest.raises(InvalidItemPoolError):
        ip.add_item(23)

    with pytest.raises(DuplicateItemError):
        ip.add_item(item2)

def test_remove_item():
    item1 = Item('bread', 3.25)
    ip = ItemPool()
    ip.add_item(item1)
    with pytest.raises(NonExistingItemError):
        ip.remove_item('Banana')

def test_item_pool_repr():
    item1 = Item('bread', 3.25)
    ip = ItemPool()
    ip.add_item(item1)
    assert repr(ip) == "ItemPool({'bread': Item(bread, 3.25)})"
    
def test_item_pool_eq():
    ip_1 = ItemPool(({'bread': Item('bread', 3.25)}))
    ip_2 = ItemPool()
    ip_3 = ItemPool(({'Soap': Item('Soap', 6.25)}))
    ip_2.add_item(Item('bread', 3.25))
    assert ip_1 == ip_2
    assert ip_2 != ip_3


"""ShoppingList Class Tests"""
def test_shopping_list_len():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    item4 = Item("Hotel Room", 255.00)
    item5 = Item("Beef Steak", 25.18)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    ip.add_item(item4)
    ip.add_item(item5)
    sp = ShoppingList(size=3, quantities=[3, 2, 4], item_pool=ip)
    assert len(sp) == 3

def test_shopping_get_item_price():
    item2 = Item("Macbook", 1999.99)
    ip = ItemPool()
    ip.add_item(item2)
    sp = ShoppingList(size=1, quantities=[1], item_pool=ip)
    assert sp.get_item_price(0) == 1999.99

def test_shopping_list_total_price():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    item4 = Item("Hotel Room", 255.00)
    item5 = Item("Beef Steak", 25.18)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    ip.add_item(item4)
    ip.add_item(item5)
    sp = ShoppingList(size=4, quantities=[1, 1, 1, 1], item_pool=ip)
    assert sp.get_total_price() == 2284.42

def test_refresh():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    item4 = Item("Hotel Room", 255.00)
    item5 = Item("Beef Steak", 25.18)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    ip.add_item(item4)
    ip.add_item(item5)
    sp = ShoppingList(size=4, quantities=[1, 1, 1, 1], item_pool=ip)

    sp.refresh(ip, 2, [1,2,3])
    assert len(sp) == 2

    quantities = [1,2]
    sp.refresh(ip, 3, quantities)
    assert len(sp) > len(quantities)

    sp.refresh(ip)
    assert len(sp) > 0

    with pytest.raises(ValueError):
        sp.refresh(ip, "2")
    with pytest.raises(InvalidShoppingListSizeError):
        sp.refresh(ip, 7)
    with pytest.raises(ValueError):
        sp.refresh(ip, 2, 3)
    with pytest.raises(ValueError):
        sp.refresh(ip, 2, [1, '2'])

test_refresh()
"""AppEngine Class Tests"""
def test_valid_appengine_init():
    ap = AppEngine()
    assert ap.shopping_list == None
    assert ap.items == None

def test_process_answer():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    sp = ShoppingList(size=2, quantities=[1, 1], item_pool=ip)
    app = AppCLI(sp, ip)
    app.app_engine.correct_answer = round(float(100), 2)
    app.app_engine.process_answer('100.00')
    assert app.app_engine.message == 'Correct!'

    app.app_engine.correct_answer = round(float(100), 2)
    app.app_engine.process_answer('10.00')
    assert app.app_engine.message == 'Not Correct! (Expected $"100.00")\nYou answered "$10.00".'

    app.app_engine.correct_answer = round(float(100), 2)
    app.app_engine.process_answer('hello')
    assert app.app_engine.message == "The provided answer is not a valid number!"

def test_process_add_item():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    item4 = Item("Hotel Room", 255.00)
    item5 = Item("Beef Steak", 25.18)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    ip.add_item(item4)
    ip.add_item(item5)
    sp = ShoppingList(size=4, quantities=[1, 1, 1, 1], item_pool=ip)
    app = AppCLI(sp, ip)
    app.app_engine.process_add_item('add Banana: 0.99')
    assert 'Banana' in app.app_engine.items.items

def test_process_add_invalid_item():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    item4 = Item("Hotel Room", 255.00)
    item5 = Item("Beef Steak", 25.18)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    ip.add_item(item4)
    ip.add_item(item5)
    sp = ShoppingList(size=4, quantities=[1, 1, 1, 1], item_pool=ip)
    app = AppCLI(sp, ip)

    app.app_engine.process_add_item('add Banana: fdaksd')
    assert app.app_engine.message == "could not convert string to float: 'fdaksd' " 

    app.app_engine.process_add_item('add : 0.99')
    assert app.app_engine.message == "Item name string cannot be empty."

    app.app_engine.process_add_item('add j98jj')
    assert app.app_engine.message == 'Cannot add "j98jj".\nUsage: add <item_name>: <item_price>'

    app.app_engine.process_add_item('add Beef Steak: 30.00')
    assert app.app_engine.message == 'Duplicate!'

def test_process_del_item():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    sp = ShoppingList(size=2, quantities=[1, 1], item_pool=ip)
    app = AppCLI(sp, ip)
    app.app_engine.process_del_item('del Milk')
    assert 'Milk' not in app.app_engine.items.items

def test_process_del_invalid_item():
    item2 = Item("Macbook", 1999.99)
    item3 = Item("Milk", 4.25)
    ip = ItemPool()
    ip.add_item(item2)
    ip.add_item(item3)
    sp = ShoppingList(size=2, quantities=[1, 1], item_pool=ip)
    app = AppCLI(sp, ip)
    app.app_engine.process_del_item('del Soap')
    assert app.app_engine.message == 'Item named "Soap" is not present in the item pool.'
