UNITS = {'h': 3600, 'm': 60, 's': 1}


def parse_duration(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError('empty duration')
    total, number, seen = 0, '', set()
    for char in text.strip():
        if char.isdigit():
            number += char
        elif char in UNITS and number and char not in seen:
            total += int(number) * UNITS[char]
            number = ''
            seen.add(char)
        else:
            raise ValueError('bad duration: ' + text)
    if number:
        raise ValueError('trailing number without unit')
    return total
