email= 'hellor!.com' 
valid=True
email=email.strip()


if len(email)<1: 
        print("Email is empty")
        valid=False

if not'@' in email:
    print("Email must contain @ to proceed")
    valid=False

if not '.' in email:
    print("Email must contain . to proceed")
    valid=False

if len(email)>254:
    print("Email must be less than 254 characters")
    valid=False

if not email[0].isalnum():
    print("Email must start with a letter or number")
    valid=False

if not email[-1].isalnum():
    print("Email must end with a letter or number")
    valid=False

if not email.endswith((".com", ".org", ".net")):
    print("Email must end with .com or .org or .net")
    valid=False

if valid==True :
    print("Email is valid")
