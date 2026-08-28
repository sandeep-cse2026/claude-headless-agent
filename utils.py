def calculate_average(numbers):
    if not numbers:
        raise ValueError("calculate_average requires a non-empty iterable")
    total = 0
    for num in numbers:
        if not isinstance(num, (int, float)) or isinstance(num, bool):
            raise TypeError(
                f"calculate_average expects numeric values, got {type(num).__name__}"
            )
        total += num
    return total / len(numbers)


def get_user_name(user):
    if user is None:
        raise ValueError("get_user_name requires a user, got None")
    if not isinstance(user, dict):
        raise TypeError(
            f"get_user_name expects a dict, got {type(user).__name__}"
        )
    if "name" not in user:
        raise KeyError("user dict is missing required 'name' key")
    name = user["name"]
    if not isinstance(name, str):
        raise TypeError(
            f"user['name'] must be a string, got {type(name).__name__}"
        )
    return name.upper()
