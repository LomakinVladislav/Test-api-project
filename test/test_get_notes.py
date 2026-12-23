import json


def test_get_notes(notes_client, setup_teardown_note):
    note_id = setup_teardown_note

    response = notes_client.get_notes()
    assert response.status_code == 200, (
        f"Expected 200, got {response.status_code}. Body: {response.text}"
    )

    notes = json.loads(response.text)

    note = next((n for n in notes if n["id"] == note_id), None)
    assert note, f"Expected note with id={note_id}, got None"
    assert note["title"] and note["content"] and note["date_posted"], (
        f"Expected non-empty fields, got: {note}"
    )


def test_get_notes_without_token(notes_client_without_token):
    response = notes_client_without_token.get_notes()
    assert response.status_code == 401, (
        f"Expected 401, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Token is missing!", (
        f"Expected 'Token is missing!', got '{message}'"
    )


def test_get_notes_with_invalid_token(notes_client_with_invalid_token):
    response = notes_client_with_invalid_token.get_notes()
    assert response.status_code == 403, (
        f"Expected 403, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Token is invalid or expired!", (
        f"Expected 'Token is invalid or expired!', got '{message}'"
    )
