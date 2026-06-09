"""
Global scope and shadowing
"""

def get_length(names: str) ->int:
    print(f"{name} is {len(names)} characters long")
    return len(names)

if __name__ == '__main__':

    name: str = "Hello"
    print(f"length of name : {name} is {get_length(name)}")
    print(f"value passing checking depedencies : {get_length("worlds")}")