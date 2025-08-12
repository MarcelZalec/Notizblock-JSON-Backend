from tinydb import TinyDB, where
from tinydb.storages import JSONStorage
from tinydb_serialization import Serializer
from tinydb.middlewares import CachingMiddleware
from datetime import datetime
import uuid
import json

# Eigene Storage-Klasse mit schöner Formatierung
class PrettyJSONStorage(JSONStorage):
    def write(self, data):
        with open(self._handle.name, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)  # ← wichtig: indent + UTF-8

class DatetimeSerializer(Serializer):
    OBJ_CLASS = datetime  # Welche Klasse serialisiert wird

    def encode(self, obj):
        return obj.isoformat()  # z. B. '2025-08-06T19:37:20.567946'

    def decode(self, s):
        return datetime.fromisoformat(s)


class Note:
    def __init__(self, title, content, created_at=None, note_id=None):
        # Validierung vor dem Erstellen
        if not self.validate_note_data({'title': title, 'description': content}):
            raise ValueError("Ungültige Eingabedaten für Note")
        
        self.id = note_id or str(uuid.uuid4())
        self.title = title
        self.content = content
        self.created_at = created_at or datetime.now()

    def to_dict(self):
        return {
            'title': self.title,
            'description': self.content,
            'created_at': self.created_at.isoformat()
        }
    
    @staticmethod
    def validate_note_data(data):
        if not isinstance(data, dict):
            return False
        if 'title' not in data or 'description' not in data:
            return False
        if not isinstance(data['title'], str) or not isinstance(data['description'], str):
            return False
        if len(data['title']) > 100 or len(data['description']) > 1000:
            return False
        return True


class Table:
    def __init__(self, tinydb_table):
        self._table = tinydb_table

    def insert(self, note_dict):
        if self.exists(note_dict['id']):
            raise ValueError(f"Note with ID {note_dict['id']} already exists")
        self._table.insert(note_dict)

    def update(self, note_dict):
        if not self.exists(note_dict['id']):
            raise ValueError(f"Note with ID {note_dict['id']} does not exist")
        self._table.update(note_dict, where('id') == note_dict['id'])

    def get(self, note_id):
        return self._table.get(where('id') == note_id)

    def delete(self, note_id):
        self._table.remove(where('id') == note_id)

    def exists(self, note_id):
        return self._table.contains(where('id') == note_id)

    def all(self):
        return self._table.all()