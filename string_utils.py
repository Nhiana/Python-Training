#string_utils.py

def reverse(text):
    return text[::-1]

def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

def word_count(text):
    return len(text.split())



