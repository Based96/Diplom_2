import random
import string
from datetime import datetime


def generate_unique_user_data():
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_str = ''.join(random.choices(string.ascii_lowercase, k=6))
    unique_suffix = f"{timestamp}_{random_str}"
    return {
        "email": f"test_user_{unique_suffix}@example.com",
        "password": f"pass_{unique_suffix}",
        "name": f"User_{unique_suffix}"}