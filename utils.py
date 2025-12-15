def get_int(prompt: str, min_v: int, max_v: int) -> int:
    while True:
        try:
            value = int(input(prompt))
            if min_v <= value <= max_v:
                return value
        except ValueError:
            pass
        print(f"Введите число от {min_v} до {max_v}")