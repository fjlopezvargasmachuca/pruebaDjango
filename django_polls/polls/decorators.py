from functools import wraps
from datetime import datetime

def login_required(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            from django.http import HttpResponseRedirect
            return HttpResponseRedirect("/login/")
        return func(request, *args, **kwargs)
    return wrapper

def log_to_file(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        real_func = func
        while hasattr(real_func, "__wrapped__"):
            real_func = real_func.__wrapped__

        with open("log.txt", "a") as f:
            f.write(f"[{now}] Llamando a {real_func.__name__}\n")
            f.write(f"Args: {args}, Kwargs: {kwargs}\n")

        result = func(*args, **kwargs)

        with open("log.txt", "a") as f:
            f.write(f"[{now}] Resultado: {result}\n\n")

        return result

    return wrapper