import uuid


def data_for_create_note():
    title = f"title_{uuid.uuid4()}"
    content = f"content_{uuid.uuid4()}"
    return title, content


def data_for_register():
    suffix = uuid.uuid4().hex[:8]
    email = f"email_{suffix}@example.com"
    password = "Test1234!"
    username = f"user_{suffix}"
    return email, password, username
