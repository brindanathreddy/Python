is_admin=False  
is_moderator=True
is_banned=True
is_verified=True
print((is_admin or is_moderator) and (not is_banned or is_verified))