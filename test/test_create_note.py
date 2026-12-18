import json

from utils.data_test import data_for_create_note


def test_create_note(notes_client, teardown_note):
    title, content = data_for_create_note()

    response = notes_client.create_note(title, content)
    assert response.status_code == 201, response.text
    assert json.loads(response.text)["message"] == "Заметка создана!", \
        response.text

    notes = json.loads(notes_client.get_notes().text)
    created = next((n for n in notes if n["title"] == title), None)
    assert created, f"Заметка {title} не найдена"
    assert created["title"] == title
    assert created["content"] == content

    teardown_note.append(created["id"])
