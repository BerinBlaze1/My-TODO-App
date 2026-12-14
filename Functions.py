def get_todos(filepath="todos.txt"):
    """read a text file and return a list of todos"""
    with open(filepath, "r") as file_local:
        todos_local=file_local.readlines()
    return todos_local

def write_todos(todos_arg, filepath="todos.txt"):
    """write todos in text file"""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)


if __name__ == "__main__":
    print("Hello")

test = get_todos()
print(test)