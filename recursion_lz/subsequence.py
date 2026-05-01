def is_palindrome(s):
	if len(s) < 2:
		return True
	if s[0] != s[-1]:
		return False
	return is_palindrome(s[1:-1])

def get_longest(s):
    if is_palindrome(s):
        return s
    res_left = get_longest(s[1:])
    res_right = get_longest(s[:-1])
    if len(res_left) >= len(res_right):
        return res_left
    return res_right
