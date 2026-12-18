import json


def test_get_notes(notes_client, setup_teardown_note):
    note_id = setup_teardown_note

    response = notes_client.get_notes()
    assert response.status_code == 200

    notes = json.loads(response.text)

    note = next((n for n in notes if n["id"] == note_id), None)
    assert note, f"Заметка {note_id} не найдена"
    assert note["title"] and note["content"] and note["date_posted"]
