from server import notes_table, Note
from datetime import datetime
import uuid
from classes import Note, Table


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

# Neue Notiz mit zufälliger ID
def add_note(data, table):
    if not validate_note_data(data):
        return {'error': 'Ungültige Eingabe'}, 400

    note_id = str(uuid.uuid4())
    note = Note(title=data['title'], content=data['description'], note_id=note_id)
    table.insert(note.to_dict())

    return note.to_dict(), 201

# Alle Notizen anzeigen
def list_notes():
    for i, eintrag in enumerate(notes_table.all(), start=1):
        print(f"📝 Notiz {i}")
        print(f"  Titel : {eintrag['title']}")
        print(f"  Inhalt: {eintrag['content']}")
        print("-" * 30)

# Notiz bearbeiten per ID
def edit_note(note_id, new_content):
    notes_table.update({'content': new_content}, Note.id == note_id)

# Notiz löschen per ID
def delete_note(note_id):
    notes_table.remove(Note.id == note_id)

# Beispiel-Nutzung
if __name__ == "__main__":
    id1 = add_note("Einkaufsliste", "Milch, Brot, Käse", tags=["privat", "todo"])
    print("Notiz eins erstellt ✅")
    id2 = add_note("Projektideen", "Notizblock mit TinyDB", tags=["coding"])
    print("Notiz zwei erstellt ✅")
    print(f"🔍 Anzahl der Notizen: {len(notes_table)}")
    list_notes()

    # Notiz bearbeiten
    edit_note(id1, "Milch, Brot, Käse, Eier")

    # Notiz löschen
    delete_note(id2)