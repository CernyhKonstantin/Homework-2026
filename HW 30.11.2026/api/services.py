import random

FORTUNES = [
    "A new opportunity will appear when you least expect it.",
    "Small steps today will lead to meaningful progress.",
    "A kind word from you can change someone's day.",
    "Trust your preparation and take the next step.",
    "A challenge is often a lesson in disguise.",
    "Your curiosity will open an unexpected door.",
    "Good things grow when you give them time.",
    "A fresh idea will bring a useful new perspective.",
]


def get_random_fortune():
    return random.choice(FORTUNES)


def generate_random_number(minimum=0, maximum=100):
    return random.randint(minimum, maximum)


def generate_number_set(count, minimum=0, maximum=100, unique=False):
    if unique:
        if count > maximum - minimum + 1:
            raise ValueError("Count is larger than the number of unique values in the range.")
        return random.sample(range(minimum, maximum + 1), count)
    return [generate_random_number(minimum, maximum) for _ in range(count)]
