string = "gadag"
s = string.lower().replace(" ", "")
if s == s[::-1]:
    print(string, "is a palindrome.")
else:
    print(string, "is not a palindrome.")
