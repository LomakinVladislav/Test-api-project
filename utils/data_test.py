import uuid


def data_for_create_note():
    title = f"title_{uuid.uuid4()}"
    content = f"content_{uuid.uuid4()}"
    return title, content
