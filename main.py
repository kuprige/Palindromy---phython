from palindrome import is_palindrome

word = input("Podaj słowo: ")
if is_palindrome(word):
    print("To jest palindrom!")
else:
    print("To nie jest palindrom.")