def log_exception(func, log_file="error.log"):
    try:
        return func()
    except Exception as exc:
        with open(log_file, "a", encoding="utf-8") as file:
            file.write(f"{type(exc).__name__}: {exc}\n")
        return None

