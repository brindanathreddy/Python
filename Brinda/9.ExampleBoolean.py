#evaluating 3 conditions using boolean operators
#task
#allow user to enter only if they are logged in or if they are a guest user
#the user must not be banned

is_logged_in = False
is_guest= True
is_banned = False

print((is_logged_in or is_guest )and not is_banned) 