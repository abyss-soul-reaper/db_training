def clear_screen():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def operations_map(operations):
    OPERATIONS_MAP = {idx: operation for idx, operation in enumerate(operations, 1)}
    return OPERATIONS_MAP

def make_params(*args):
    return tuple(args)
