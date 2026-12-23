import json

from utils.data_test import data_for_create_note
from utils.helpers import find_note_by_title


def test_create_note(notes_client, teardown_note):
    title, content = data_for_create_note()

    response = notes_client.create_note(title, content)
    assert response.status_code == 201, (
        f"Expected 201, got {response.status_code}. Body: {response.text}"
    )

    created = find_note_by_title(notes_client, title)
    teardown_note.append(created["id"])

    message = json.loads(response.text)["message"]
    assert message == "Заметка создана!", (
        f"Expected 'Заметка создана!', got '{message}'"
    )
    assert created["title"] == title
    assert created["content"] == content


def test_create_note_without_token(notes_client_without_token):
    response = notes_client_without_token.create_note()
    assert response.status_code == 401, (
        f"Expected 401, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Token is missing!", (
        f"Expected 'Token is missing!', got '{message}'"
    )


def test_create_note_with_invalid_token(notes_client_with_invalid_token):
    response = notes_client_with_invalid_token.create_note()
    assert response.status_code == 403, (
        f"Expected 403, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Token is invalid or expired!", (
        f"Expected 'Token is invalid or expired!', got '{message}'"
    )
