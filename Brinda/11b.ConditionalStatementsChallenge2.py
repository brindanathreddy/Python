
email='minins'
password="mininsBraily"
valid=True

if len(password) <1:
    print('password must not be empty')
    valid=False

else:
    if len(password)<8:
        print("password must be at least 8 characters long")
        valid=False

    if not any (c.isupper() for c in password):
        print("password must contain at least one uppercase letter")
        valid=False
    
    if not any (c.islower() for c in password):
        print("password must contain at least one lowercase letter")
        valid=False

    if " " in password:
        print("password must not contain spaces")
        valid=False

    if password==email:
        print("password must not be the same as email")
        valid=False

    if not password.isalnum():
        print("password must contain only letters and numbers")
        valid=False

    if valid==True:
        print("password is valid")
