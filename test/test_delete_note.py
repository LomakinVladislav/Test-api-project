import json


def test_delete_note(notes_client, note_id):
    response = notes_client.delete_note(note_id=note_id)
    assert response.status_code == 200, (
        f"Expected 200, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Note deleted!", (
        f"Expected 'Note deleted!', got '{message}'"
    )

    notes = json.loads(notes_client.get_notes().text)
    assert all(n["id"] != note_id for n in notes), (
        f"Note {note_id} is still on the list"
    )


def test_delete_note_without_token(
        notes_client_without_token, setup_teardown_note
):
    response = notes_client_without_token.delete_note(
        note_id=setup_teardown_note
    )
    assert response.status_code == 401, (
        f"Expected 401, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Token is missing!", (
        f"Expected 'Token is missing!', got '{message}'"
    )


def test_delete_note_with_invalid_token(
        notes_client_with_invalid_token, setup_teardown_note
):
    response = notes_client_with_invalid_token.delete_note(
        note_id=setup_teardown_note
    )
    assert response.status_code == 403, (
        f"Expected 403, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Token is invalid or expired!", (
        f"Expected 'Token is invalid or expired!', got '{message}'"
    )


def test_delete_others_note(notes_client_other, setup_teardown_note):
    response = notes_client_other.delete_note(note_id=setup_teardown_note)
    assert response.status_code == 409, (
        f"Expected 409, got {response.status_code}. Body: {response.text}"
    )

    message = json.loads(response.text)["message"]
    assert message == "Not authorized to delete this note", (
        f"Expected 'Not authorized to delete this note!', got '{message}'"
    )
