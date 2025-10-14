import datetime

from ai_ppp_python_review_solutions import write_todo_list, read_todo_list

# --- CODE TO COMPLETE: Todo Class ---
# The Todo class represents a single task.
# It should have a task name, a due date, and a completion status (all as private variables).
# You need to fill in the methods to manage these attributes.
# HINT: The main_cli.py file expects a `to_dict` method that returns a dictionary like:
# {'task': 'task name', 'date': datetime.date(2025, 1, 1), 'completed': False}
# Also, the __str__ method should format the output nicely.

class Todo:
    """
    Represents a single To-Do item. Stores task name, date, and completion status.
    """
    REPLACE_ME = None
    def __init__(self, task, date, completed=False): # what should the default value be?
        # TODO: Your code here
        self.__task = task
        self.__date = datetime.date(date.year, date.month, date.day)
        self.__completed = completed

    def get_task(self):
        # TODO: Your code here
        return self.__task

    def get_date(self):
        # TODO: Your code here
        return self.__date
    
    def is_completed(self):
        return self.__completed

    def set_task(self, new_task):
        self.__task = new_task
        return self.__task

    def set_date(self, new_date):
        # TODO: Your code here
        self.__date = new_date
        return self.__date

    def set_completed(self, status):
        # TODO: Your code here
        self.__completed = status
        return self.__completed

    def toggle_completion(self):
        # TODO: Your code here
        self.__completed = not self.__completed

    def to_dict(self):
        """
        Converts the Todo object to dictionary format with keys like: 
        {'task': 'task name', 'date': datetime.date(2025, 1, 1), 'completed': False}
        """
        # TODO: Your code here
        todo_dict = dict()
        todo_dict['task'] = self.__task
        todo_dict['date'] = self.__date
        todo_dict['completed'] = self.__completed
        return todo_dict

    def __str__(self):
        # TODO: Your code here
        mark = ''
        if self.__completed == True:
            mark = 'x'
        else:
            mark = 'o'
        #return str(self.to_dict())
        return f'{mark} {self.__date}: {self.__task}'

today = datetime.date.today()
new_todo=Todo('Clean room', today)

# --- CODE TO COMPLETE: TodoList Class ---
# The TodoList class manages a collection of Todo objects.
# This is the central hub for adding, removing, and updating tasks.
# It should store a list of Todo objects (private variable).

class TodoList:
    """
    Manages a collection of Todo objects for a specific list.
    """
    def __init__(self, name):
        # TODO: Your code here
        self.__name = name
        self.__list = []

    def get_name(self):
        # TODO: Your code here: Return the list's name
        return self.__name

    def get_items(self):
        # TODO: Your code here: Return the list of Todo items
        return self.__list

    def set_name(self, new_name):
        # TODO: Your code here: Update the list's name
        self.__name = new_name
        return self.__name
        
    def set_items(self, new_items):
        # TODO: Your code here: Update the list of Todo items
        self.__list = new_items
        return self.__list

    def add_task(self, task_name, date):
        # TODO: Your code here: Create a new Todo object and add it to the list of items.
        new_task = Todo(task_name, date)
        self.__list.append(new_task)

    def remove_task(self, index):
        """Removes a task by its 0-based index."""
        # TODO Your code here: Safely remove the item at the specified index.
        del self.__list[index]

    REPLACE_THIS = None
    def mark_complete(self, index, status=True): # what might the default status be for mark complete?
        """Sets the completion status of a task by its 0-based index."""
        # TODO Your code here: Use the index to find the correct Todo object and update its status.
        task = self.__list[index]
        task.set_completed(status)

    def save_to_file(self, file_path):
        """
        Use the functions implemented by another group (io_utils.py).
        """            

    def load_from_file(self, file_path):
        """
        Use the functions implemented by another group (io_utils.py).
        """
        pass

    def __str__(self):
        """
        Returns a formatted string representing the list.
        """
        out = ''
        for todo_item in self.__list:
            out += todo_item.__str__() + '\n'
        return out



# --- Example Use (for testing) ---
# Students should run this file directly to check their class implementations.
if __name__ == '__main__':
    print("--- Group 1: Testing Todo and TodoList classes ---")

    # The group should use this section to test their code.
    # For example:
    my_list = TodoList("My Test List")
    today = datetime.date.today()
    
    # Check if add_task works
    print("\nAdding tasks...")
    my_list.add_task("Test task 1", today)
    my_list.add_task("Test task 2", today)
    print(my_list)
    
    # Check if mark_complete works
    print("\nMarking task 1 as complete...")
    my_list.mark_complete(0)
    print(my_list)
    
    # Check to_dict method
    print("\nChecking to_dict output for the first item...")
    print(my_list.get_items()[0].to_dict())