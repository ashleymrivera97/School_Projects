def create_container(container_type: str):
    if container_type == 'list':
        return []
    elif container_type == 'dict':
        return {}
    elif container_type == 'set':
        return set()
    elif container_type == 'tuple':
        return tuple()
    else:
        print('Cannot initiate container for given input.')

assert create_container('list') == []
assert create_container('dict') == {}
assert create_container('set') == set()
assert create_container('tuple') == tuple()

def access_item(item: int, container):

    if type(container) == set:
        if item in container:
            return True
        else:
            return False
        
    elif type(container) == dict:
        return container[item]
    
    elif type(container) == list or tuple:
        return container[item]

    
def add_item(item, container, position=None):

    if type(container) == set:
        container.add(item)
        return container
        
    elif type(container) == dict:
        if type(item) == tuple and len(item) == 2:
            container[item[0]] = item[1]
            return container
        else:
            container[item] = None
            return container
    
    elif type(container) == list:
        if position == None:
            container.append(item)
            return container
        else:
            container.insert(position, item)
            return container
        
    elif type(container) == tuple:
        if position == None:
            container = container + (item,)
            return container
        else:
            container = list(container)
            container.insert(position, item)
            return(tuple(container))

assert add_item(5, [1, 2, 3, 4]) == [1, 2, 3, 4, 5]
assert add_item('c', ['a', 'b', 'd', 'e'], 2) == ['a', 'b', 'c', 'd', 'e']
container = {1: 'a', 3: 'c', 4: 'd'}
assert (add_item(2, container) == {1: 'a', 2: None, 3: 'c', 4: 'd'})
container = {1: 'a', 3: 'c', 4: 'd'}
assert (add_item((2, 'b'), container) == {1: 'a', 2: 'b', 3: 'c', 4: 'd'})
assert add_item(2, {1, 4}) == {1, 4, 2}
assert add_item(5, (1, 2, 3, 4)) == (1, 2, 3, 4, 5)
assert add_item('c', ('a', 'b', 'd', 'e'), 2) == ('a', 'b', 'c', 'd', 'e')

def remove_item(item, container, multi=True):

    if type(container) == set:
        container.remove(item)
        return container
        
    elif type(container) == dict:
        container.pop(item)
        return container
    
    elif type(container) == list:
        if multi == False:
            container.remove(item)
            return container
        else:
            for val in container:
                if val == item:
                    container.remove(val)
            return container
    elif type(container) == tuple:
        if multi == False:
            container = list(container)
            container.remove(item)
            return tuple(container)
        else:
            container = list(container)
            for val in container:
                if val == item:
                    container.remove(val)
            return tuple(container)
        
assert remove_item(1, [1, 2, 3, 4, 1]) == [2, 3, 4]
assert remove_item(1, [1, 2, 3, 4, 1], False) == [2, 3, 4, 1]
container = {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
assert remove_item(2, container) == {1: 'a', 3: 'c', 4: 'd'}
assert remove_item(3, {1, 2, 3, 4}) == {1, 2, 4}
assert remove_item(1, (1, 2, 3, 4, 1)) == (2, 3, 4)
assert remove_item(1, (1, 2, 3, 4, 1), False) == (2, 3, 4, 1)

def update_item(orig_item, new_item, container, multi=True):
    if type(container) == list:
        if multi == False:
            index = container.index(orig_item)
            container[index] = new_item
            return container
        else:
            for item in container:
                if item == orig_item:
                    index = container.index(orig_item)
                    container[index] = new_item
            return container

    elif type(container) == dict:
        if type(new_item) == tuple and len(new_item) == 2:
            container.pop(orig_item)
            container[new_item[0]] = new_item[1]
            return container
        else:
            container[orig_item] = new_item
            return container
    
    elif type(container) == set:
        container.remove(orig_item)
        container.add(new_item)
        return container
    
    elif type(container) == tuple:
        if multi == False:
            container = list(container)
            index = container.index(orig_item)
            container[index] = new_item
            return tuple(container)
        else:
            container = list(container)
            for item in container:
                if item == orig_item:
                    index = container.index(orig_item)
                    container[index] = new_item
            return tuple(container)


assert update_item(1, 8, [1, 2, 3, 4, 1]) == [8, 2, 3, 4, 8]
assert update_item(1, 8, [1, 2, 3, 4, 1], False) == [8, 2, 3, 4, 1]
assert update_item(2, 8, {1, 2, 3, 4}) == {1, 8, 3, 4}
assert update_item(2, 8, {1, 2, 3, 4}, multi=False) == {1, 8, 3, 4}
container = {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
assert update_item(1, 'h', container) == {1: 'h', 2: 'b', 3: 'c', 4: 'd'}
container = {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
assert update_item(1, (5, 'h'), container) == {5: 'h', 2: 'b', 3: 'c', 4: 'd'}
assert update_item(1, 8, (1, 2, 3, 4, 1)) == (8, 2, 3, 4, 8)

def convert_container(container, container_type):
    
    if type(container) == list:
        if container_type == 'list':
            return container
        
        elif container_type == 'dict':
            new_dict = create_container(container_type)
            for item in container:
                add_item(item, new_dict)
            return new_dict
        
        elif container_type == 'set':
            new_set = create_container(container_type)
            for item in container:
                add_item(item, new_set)
            return new_set
        
        elif container_type == 'tuple':
            new_tuple = tuple(container)
            return new_tuple
        
    elif type(container) == dict:

        if container_type == 'dict':
            return container
        
        elif container_type == 'list':
            new_list = create_container(container_type)
            for key, value in container.items():
                new_list.append((key, value))
            return new_list
        
        elif container_type == 'set':
            new_set = create_container(container_type)
            for key, value in container.items():
                add_item((key,value), new_set)
            return new_set
        
        elif container_type == 'tuple':
            new_tuple = create_container(container_type)
            for key, value in container.items():
                item = (key, value)
                # add_item(item, new_tuple)
                new_tuple = new_tuple + (item,)
            return new_tuple
    
    elif type(container) == set:

        if container_type == 'set':
            return container
        
        elif container_type == 'list':
            new_list = list(container)
            return new_list
        
        elif container_type == 'dict':
            new_dict = create_container(container_type)
            for item in container:
                add_item(item, new_dict)
            return new_dict
        
        elif container_type == 'tuple':
            return tuple(container)
        
    elif type(container) == tuple:

        if container_type == 'tuple':
            return container
        
        elif container_type == 'list':
            return list(container)
        
        elif container_type == 'dict':
            new_dict = create_container(container_type)
            for item in container:
                add_item(item, new_dict)
            return new_dict
        
        elif container_type == 'set':
            return set(container)




assert convert_container([1, 2, 3, 4], 'dict') ==\
        {1: None, 2: None, 3: None, 4: None}
assert convert_container([1, (2, 'a'), 3, (4, 'b')], 'dict') ==\
        {1: None, 2: 'a', 3: None, 4: 'b'}
assert convert_container([1, 2, 3, 4], 'set') == {1, 2, 3, 4}
assert convert_container([1, 2, 3, 4], 'tuple') ==\
        (1, 2, 3, 4)

orig_dict = {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
new_list = [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd')]
assert sorted(convert_container(orig_dict, 'list')) == new_list

orig_dict = {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
new_set = {(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd')}
assert convert_container(orig_dict, 'set') == new_set

orig_dict = {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
ref_tuple = ((1, 'a'), (2, 'b'), (3, 'c'), (4, 'd'))
new_tuple = convert_container(orig_dict, 'tuple')
assert type(new_tuple) is tuple
assert tuple(sorted(new_tuple)) == ref_tuple

assert sorted(convert_container({1, 2, 3, 4}, 'list')) == [1, 2, 3, 4]

assert convert_container({1, 2, 3, 4}, 'dict') ==\
        {1: None, 2: None, 3: None, 4: None}
 
assert convert_container({1, (2, 'a'), 3, (4, 'b')}, 'dict') ==\
        {1: None, 2: 'a', 3: None, 4: 'b'}

new_tuple = convert_container({1, 2, 3, 4}, 'tuple')
assert type(new_tuple) is tuple
assert tuple(sorted(new_tuple)) ==\
    (1, 2, 3, 4)
 
assert convert_container((1, 2, 3, 4), 'list') ==\
        [1, 2, 3, 4]
assert convert_container((1, 2, 3, 4), 'dict') ==\
        {1: None, 2: None, 3: None, 4: None}
assert convert_container((1, (2, 'a'), 3, (4, 'b')), 'dict') ==\
        {1: None, 2: 'a', 3: None, 4: 'b'}
assert convert_container((1, 2, 3, 4), 'set') == {1, 2, 3, 4}
