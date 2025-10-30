def get_input(prompt, cast_func=str, optional=False, allow_empty=False):
    while True:
        value = input(prompt)
        if allow_empty and value.strip() == '':
            return None
        try:
            return cast_func(value) if value.strip() != '' else (None if optional else value)
        except Exception:
            print(f"Invalid input. Please enter a value of type {cast_func.__name__}.")
