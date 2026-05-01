def is_palindrom (text):
    reversed_text = text[::-1]
    if text != reversed_text:
        return 'Not palindrom'
    return 'Palindrom'
