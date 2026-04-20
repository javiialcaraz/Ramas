def send_email_to(recipient, subject, message):
    send_email(recipient.email, subject, message)

def send_email_to_user(user):
    send_email_to(user, "Welcome", "Thanks for signing up!")

def send_email_to_admin(admin):
    send_email_to(admin, "Admin Access", "You have admin privileges.")
