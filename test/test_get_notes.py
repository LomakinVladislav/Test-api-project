import json

from api.notes_api import NotesApi


def test_get_notes(notes_client, setup_teardown_note):
    note_id = setup_teardown_note

    response = notes_client.get_notes()
    assert response.status_code == 200

    notes = json.loads(response.text)

    note = next((n for n in notes if n["id"] == note_id), None)
    assert note, f"Заметка {note_id} не найдена"
    assert note["title"] and note["content"] and note["date_posted"]


def test_get_notes_without_token():
    client = NotesApi(token=None)
    response = client.get_notes()
    assert response.status_code == 401
    assert json.loads(response.text)["message"] == "Token is missing!"


def test_get_notes_with_invalid_token():
    client = NotesApi(token="invalid_token")
    response = client.get_notes()
    assert response.status_code == 403
    assert json.loads(response.text)["message"] == (
        "Token is invalid or expired!"
    ), response.text
