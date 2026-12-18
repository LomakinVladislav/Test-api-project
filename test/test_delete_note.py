import json

from api.notes_api import NotesApi


def test_delete_note(notes_client, note_id):
    response = notes_client.delete_note(note_id=note_id)
    assert response.status_code == 200

    body = json.loads(response.text)
    assert body["message"] == "Note deleted!"

    notes = json.loads(notes_client.get_notes().text)
    assert all(n["id"] != note_id for n in notes), \
        f"Заметка {note_id} всё ещё в списке"


def test_delete_note_without_token(setup_teardown_note):
    client = NotesApi(token=None)
    response = client.delete_note(note_id=setup_teardown_note)
    assert response.status_code == 401
    assert json.loads(response.text)["message"] == "Token is missing!"


def test_delete_note_with_invalid_token(setup_teardown_note):
    client = NotesApi(token="invalid_token")
    response = client.delete_note(note_id=setup_teardown_note)
    assert response.status_code == 403
    assert json.loads(response.text)["message"] == (
        "Token is invalid or expired!"
    ), response.text


def test_delete_others_note(notes_client, setup_teardown_note_other):
    response = notes_client.delete_note(note_id=setup_teardown_note_other)
    assert response.status_code == 409
    assert json.loads(response.text)["message"] == (
        "Not authorized to delete this note"
    ), response.text
