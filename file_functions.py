FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """ Read text file and return a list of todos."""
    with open(filepath, "r") as file_obj:
        todos_local = file_obj.readlines()
    return todos_local


def write_todos(todos_arg, filepath=FILEPATH):
    """ Write the items in todos list to the text file."""
    with open(filepath, "w") as file_obj:
        file_obj.writelines(todos_arg)

# print(f"The name of this module based on where it's ran from: {__name__}")