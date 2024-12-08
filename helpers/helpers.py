import time


def pprint(*args):
    if len(args) == 1 and isinstance(args[0], list):
        for item in args[0]:
            print(item)
    else:
        print(*args)

def debug(debug=False, *args):
    if debug:
        pprint(*args)


def time_it(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        print("--- %s seconds ---" % (time.time() - start_time))
        return result

    return wrapper