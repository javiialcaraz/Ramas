def check_user_permission(user):
    if not user.is_active():
        return "Inactive user"
    if user.is_admin():
        return "Admin access"
    return "Regular user access"
