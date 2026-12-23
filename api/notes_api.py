from api.base_api import BaseApi


class NotesApi(BaseApi):
    ENDPOINT = "/api/notes"

    def __init__(self, token=None):
        super().__init__()
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def create_note(self, title=None, content=None):
        data = {"title": title, "content": content}
        return self.post(self.ENDPOINT, json=data)

    def get_notes(self):
        return self.get(self.ENDPOINT)

    def delete_note(self, note_id=None):
        return self.delete(self.ENDPOINT, id=note_id)
