user_email=print(input("Enter your email: "))   
print(bool(user_email) and "@" in user_email and user_email.endswith(".com"))