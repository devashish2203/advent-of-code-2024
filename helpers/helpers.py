import time


def pprint(*args):
    if len(args) == 1 and isinstance(args[0], list):
        if len(args[0]) > 0 and isinstance(args[0][0], list):
            for item in args[0]:
                print(item)
            return
    print(*args)

def debug(debug=False, *args):
    if debug:
        pprint(*args)


def time_it(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        time_taken = time.time() - start_time
        print(f"Time taken for {func.__name__} is {time_taken:f} seconds")
        return result

    return wrapper