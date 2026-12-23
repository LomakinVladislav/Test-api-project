import json


def find_note_by_title(notes_client, title):
    notes = json.loads(notes_client.get_notes().text)
    note = next((n for n in notes if n["title"] == title), None)
    assert note, f"Expected note with title='{title}', got None"
    return note


def get_note_id_by_title(notes_client, title):
    return find_note_by_title(notes_client, title)["id"]
