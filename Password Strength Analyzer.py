import re

class PasswordChecker:

    def __init__(self,password):
        self.password = password

    def check_rules(self):
        yield len(self.password)>=8
        yield bool(re.search(r"\d",self.password))
        yield bool(re.search(r"[A-Z]",self.password))
        yield bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]",self.password))

    def evaluate_strength(self):
        score = sum(self.check_rules())
        if score == 4:
            return "Strong"
        elif score >= 2:
            return "Medium"
        else:
            return "Weak"

while True:
    pwd = input("Enter your password: ")
    checker = PasswordChecker(pwd)
    strength = checker.evaluate_strength()
    print(f"Password Strenght: {strength}")
    if strength == "Strong":
        break