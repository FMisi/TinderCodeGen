import random
import string

def generate_code():
    prefix = ''.join(random.choices(string.ascii_uppercase, k=2))
    
    parts = [
        ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)),
        ''.join(random.choices(string.ascii_lowercase + string.digits, k=4)),
        ''.join(random.choices(string.ascii_lowercase + string.digits, k=4)),
        ''.join(random.choices(string.ascii_lowercase + string.digits, k=4)),
        ''.join(random.choices(string.ascii_lowercase + string.digits, k=12)),
    ]
    
    return f"{prefix}." + "-".join(parts)

for _ in range(100):
    print(generate_code())
