def add_sprinkles(func):
    def wrapper(*args, **kwargs):
        print("You add Sprinkles")
        return func(*args, **kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args, **kwargs):
        print("You add Fudge")
        return func(*args, **kwargs)
    return wrapper

@add_sprinkles
@add_fudge
def get_ice_cream(flavour):
    print(f"Here is your {flavour} ice cream")

get_ice_cream("vanilla")
