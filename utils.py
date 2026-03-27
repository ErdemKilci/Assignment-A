import os
import sys
import json
import hashlib
import random
import time
import re
import subprocess

# Code Smell: Unused imports (os, sys, json, hashlib, random, time, re, subprocess)

# Vulnerability: Hardcoded password
DB_PASSWORD = "admin123"
API_KEY = "sk-abc123456789"
SECRET_TOKEN = "my_super_secret_token_2024"


def connect_to_database(host, port):
    """Connect to database with hardcoded credentials."""
    # Vulnerability: Hardcoded credentials
    username = "root"
    password = "password123"
    connection_string = f"mysql://{username}:{password}@{host}:{port}/mydb"
    return connection_string


def process_user_input(user_input):
    """Process user input without sanitization."""
    # Vulnerability: SQL Injection risk
    query = "SELECT * FROM users WHERE name = '" + user_input + "'"
    return query


def execute_command(cmd):
    """Execute a system command."""
    # Vulnerability: Command injection
    import os
    result = os.system(cmd)
    return result


# Bug: Division by zero possibility
def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)  # Bug: ZeroDivisionError if empty list


# Code Smell: Too many parameters
def create_user(first_name, last_name, email, phone, address, city, state, zip_code, country, age, gender, occupation):
    user = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "address": address,
        "city": city,
        "state": state,
        "zip_code": zip_code,
        "country": country,
        "age": age,
        "gender": gender,
        "occupation": occupation
    }
    return user


# Code Smell: Cognitive complexity too high
def complex_logic(a, b, c, d):
    result = 0
    if a > 0:
        if b > 0:
            if c > 0:
                if d > 0:
                    result = a + b + c + d
                else:
                    if a > b:
                        if c > d:
                            result = a * c
                        else:
                            result = a * d
                    else:
                        result = b * c
            else:
                if d > 0:
                    result = a + b + d
                else:
                    result = a + b
        else:
            if c > 0:
                result = a + c
            else:
                result = a
    else:
        result = 0
    return result


# Code Smell: Duplicated code blocks
def process_order_type_a(order):
    total = 0
    for item in order["items"]:
        price = item["price"]
        quantity = item["quantity"]
        subtotal = price * quantity
        if subtotal > 100:
            subtotal = subtotal * 0.9
        total += subtotal
    tax = total * 0.25
    total = total + tax
    return total


def process_order_type_b(order):
    total = 0
    for item in order["items"]:
        price = item["price"]
        quantity = item["quantity"]
        subtotal = price * quantity
        if subtotal > 100:
            subtotal = subtotal * 0.9
        total += subtotal
    tax = total * 0.25
    total = total + tax
    return total


# Bug: Unreachable code
def check_status(code):
    if code == 200:
        return "OK"
    elif code == 404:
        return "Not Found"
    elif code == 500:
        return "Server Error"
    return "Unknown"
    print("This line is never reached")  # Bug: unreachable code


# Code Smell: Empty except block
def read_config(filepath):
    try:
        with open(filepath, 'r') as f:
            data = f.read()
            return data
    except:  # Code Smell: bare except, swallows all exceptions
        pass


# Code Smell: Dead store / unused variable
def calculate_discount(price, discount_percent):
    original_price = price  # unused variable
    temp = price * 2  # unused variable
    discounted = price * (1 - discount_percent / 100)
    return discounted


# Vulnerability: Weak hashing
def hash_password(password):
    import hashlib
    return hashlib.md5(password.encode()).hexdigest()  # Vulnerability: MD5 is weak


# Code Smell: Function too long
def generate_report(data):
    report = ""
    report += "=" * 50 + "\n"
    report += "REPORT\n"
    report += "=" * 50 + "\n"
    report += "\n"
    report += "Section 1: Overview\n"
    report += "-" * 30 + "\n"
    total_items = len(data)
    report += f"Total items: {total_items}\n"
    report += "\n"
    report += "Section 2: Details\n"
    report += "-" * 30 + "\n"
    for i, item in enumerate(data):
        report += f"Item {i+1}: {item}\n"
    report += "\n"
    report += "Section 3: Summary\n"
    report += "-" * 30 + "\n"
    if total_items > 0:
        report += "Data processing complete.\n"
    else:
        report += "No data to process.\n"
    report += "\n"
    report += "Section 4: Statistics\n"
    report += "-" * 30 + "\n"
    if total_items > 0:
        report += f"First item: {data[0]}\n"
        report += f"Last item: {data[-1]}\n"
    report += "\n"
    report += "=" * 50 + "\n"
    report += "END OF REPORT\n"
    report += "=" * 50 + "\n"
    return report
