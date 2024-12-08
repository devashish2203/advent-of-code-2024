import time

def debug(*args, debug=False):
    if debug:
        print(*args)


def time_it(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        print("--- %s seconds ---" % (time.time() - start_time))
        return result

    return wrapper