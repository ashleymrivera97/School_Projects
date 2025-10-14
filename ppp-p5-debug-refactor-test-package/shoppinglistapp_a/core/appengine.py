"""This class is called in the CLI (back end)"""

from shoppinglistapp.core.items import Item


class AppEngine:
    """Provides the back-end processes for the app"""
    def __init__(self, shopping_list=None, items=None):
        self.items = items
        self.shopping_list = shopping_list
        self.continue_execution = True
        self.message = None
        self.correct_answer = None
        self.status = None

    def process_answer(self, cmd):
        """logic for handling user response after 'ask' command"""
        if isinstance(cmd, str) and not cmd.replace(".", "").isnumeric():
            self.message = "The provided answer is not a valid number!"
        else:
            answer = round(float(cmd), 2)
            if answer == self.correct_answer:
                self.message = "Correct!"
            else:
                self.message = f'Not Correct! (Expected $"{self.correct_answer:.02f}")\nYou answered "${answer:.02f}".'
        self.correct_answer = None

    def process_add_item(self, cmd):
        """logic for adding item to item pool"""
        item_str = cmd[4:]
        item_tuple = item_str.split(": ")
        if len(item_tuple) == 2:
            name, price = item_tuple
            if (isinstance(price, str) and
               not price.replace(".", "").isnumeric()):
                self.message = f"could not convert string to float: '{price}' "
            elif len(name) == 0:
                self.message = "Item name string cannot be empty."
            elif name in self.items.items:
                self.message = "Duplicate!"
            else:
                item = Item(name, float(price))
                self.items.add_item(item)
                self.message = f"{item} added successfully."
        else:
            self.message = f'Cannot add "{item_str}".\n'
            self.message += "Usage: add <item_name>: <item_price>"

    def process_del_item(self, cmd):
        """logic for removing item from item pool"""
        item_name = cmd[4:]
        if item_name not in self.items.items:
            self.message = f'Item named "{item_name}" is not present in the item pool.'
        else:
            self.items.remove_item(item_name)
            self.message = f"{item_name} removed successfully."
