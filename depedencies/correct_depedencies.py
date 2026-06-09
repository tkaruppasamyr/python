def get_length(names: str) ->int:
    #print(f"{name} is {len(names)} characters long")     #this is not a depedency
    print(f"{names} is {len(names)} characters long")
    return len(names)

def main()->None:
    name: str = "Hello"
    print(f"{get_length(name)}")
    print(f"{get_length('worlds')}")

if __name__ == '__main__':
    main()