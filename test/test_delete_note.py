import json


def test_delete_note(notes_client, note_id):
    response = notes_client.delete_note(note_id=note_id)
    assert response.status_code == 200

    body = json.loads(response.text)
    assert body["message"] == "Note deleted!"

    notes = json.loads(notes_client.get_notes().text)
    assert all(n["id"] != note_id for n in notes), \
        f"Заметка {note_id} всё ещё в списке"
