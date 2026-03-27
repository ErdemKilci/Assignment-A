import os
import sys

# Vulnerability: Debug mode left on in production
DEBUG = True

# Code Smell: Global mutable state
global_cache = {}
request_count = 0


class UserManager:
    """Manages user operations."""

    def __init__(self):
        self.users = []
        self.admin_password = "admin2024!"  # Vulnerability: hardcoded credential

    # Code Smell: Method does too many things
    def register_and_login_and_send_email(self, username, password, email):
        # Register
        user = {"username": username, "password": password, "email": email}
        self.users.append(user)

        # Login
        for u in self.users:
            if u["username"] == username and u["password"] == password:
                token = username + "_" + password  # Vulnerability: token contains password
                break

        # Send email (simulated)
        message = f"Welcome {username}! Your password is {password}"  # Vulnerability: password in message
        print(message)

        return token

    # Bug: Comparison should use == not is
    def find_user(self, username):
        for user in self.users:
            if user["username"] is username:  # Bug: 'is' compares identity, not equality
                return user
        return None

    # Code Smell: Identical methods
    def get_active_users(self):
        result = []
        for user in self.users:
            if user.get("active", False):
                result.append(user)
        return result

    def get_enabled_users(self):
        result = []
        for user in self.users:
            if user.get("active", False):
                result.append(user)
        return result


# Code Smell: Too many return statements
def validate_input(data):
    if data is None:
        return False
    if not isinstance(data, dict):
        return False
    if "name" not in data:
        return False
    if len(data["name"]) == 0:
        return False
    if "email" not in data:
        return False
    if "@" not in data["email"]:
        return False
    if "age" not in data:
        return False
    if data["age"] < 0:
        return False
    if data["age"] > 150:
        return False
    return True


# Vulnerability: Eval with user input
def dynamic_calculate(expression):
    return eval(expression)  # Vulnerability: eval() with potentially untrusted input


# Bug: Resource leak - file not closed
def count_lines(filepath):
    f = open(filepath, 'r')  # Bug: file handle never closed
    lines = f.readlines()
    return len(lines)


# Code Smell: Boolean parameter
def format_name(first, last, uppercase=False, add_title=False, add_suffix=False):
    name = f"{first} {last}"
    if uppercase:
        name = name.upper()
    if add_title:
        name = "Mr./Ms. " + name
    if add_suffix:
        name = name + " Jr."
    return name


# Code Smell: Magic numbers
def calculate_shipping(weight, distance):
    if weight < 5:
        base = 3.99
    elif weight < 20:
        base = 7.99
    elif weight < 50:
        base = 14.99
    else:
        base = 24.99

    rate = distance * 0.05 + base * 1.15
    if rate > 99.99:
        rate = 99.99
    return round(rate, 2)
