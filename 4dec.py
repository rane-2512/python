def deco(fun):
    def wrapper():
        print("Start")
        fun()
        print("End")
    return wrapper

@deco
def hello():
    print("Hello Python")

hello()
