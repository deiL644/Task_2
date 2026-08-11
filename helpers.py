from uuid import uuid4


def generate_user_data():
    unique_id = uuid4().hex
    return {
        "email": f"stellar_{unique_id}@example.com",
        "password": f"Pass_{unique_id[:12]}",
        "name": f"User_{unique_id[:8]}",
    }
