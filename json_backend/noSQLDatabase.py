import json
import os
from classes import Note

DB_PATH = "notes.json"
DEFAULT_STRUCTURE = {
    "notes": {},
    "trash": {},
    "archive": {}
}

def initialize_database():
    if not os.path.exists(DB_PATH):
        with open(DB_PATH, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_STRUCTURE, f, indent=4)
        print("📁 Datenbank wurde neu erstellt.")
    else:
        print("✅ Datenbank vorhanden.")

def load_notes():
    if not os.path.exists(DB_PATH):
        return {"notes": [], "trash": [], "archive": []}
    with open(DB_PATH, "r", encoding="utf-8") as f:
        
        return json.load(f)


def save_notes(data):
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def get_section(section):
    db = load_notes()
    notes = db.get(section, {})

    if not notes:
        return {}

    # Nur relevante Felder extrahieren
    filtered_notes = {
        note_id: {
            'title': note.get('title'),
            'description': note.get('description')
        }
        for note_id, note in notes.items()
    }

    return filtered_notes

def save_section(section, items, id=None):
    db = load_notes()
    if id is not None:
        db[section][id] = items
    else:
        db[section] = items
    
    save_notes(db)
    

def add_note(data, section="notes"):
    try:
        note = Note(title=data['title'], content=data['description'])
    except ValueError as e:
        return {'error': str(e)}, 400

    notes = get_section(section)
    note = Note(title=data['title'], content=data['description'])
    notes[note.id] = (note.to_dict())
    save_section(section, notes)

    return note.to_dict(), 201


def list_notes():
    notes = load_notes()
    for i, eintrag in enumerate(notes, start=1):
        print(f"📝 Notiz {i}")
        print(f"  Titel : {eintrag['title']}")
        print(f"  Inhalt: {eintrag['description']}")
        print(f"  Erstellt am: {eintrag['created_at']}")
        print("-" * 30)


def edit_note(note_id, new_title, new_content, section="notes"):
    notes = get_section(section)
    
    if note_id not in notes:
        return {'error': 'Notiz nicht gefunden'}, 404
    
    notes[note_id]['title'] = new_title
    notes[note_id]['description'] = new_content
    
    save_section(section, notes)
    return notes[note_id], 200


def delete_note(note_id, from_section="notes", to_section="trash"):
    source = get_section(from_section)
    note = next((n for n in source if n['id'] == note_id), None)
    if not note:
        return False

    source = [n for n in source if n['id'] != note_id]
    save_section(from_section, source)
    
    if to_section is None:
        print(f"Notiz {note_id} wurde endgültig gelöscht.")
    
    if to_section is not None:
        target = get_section(to_section)
        target.append(note)
        save_section(to_section, target)

    return True


def get_notes_with_ids(section="notes"):
    notes = get_section(section)
    return notes  # Gibt das ganze Dict zurück


def get_notes(section="notes"):
    notes = get_section(section)
    return list(notes.values())  # Gibt nur die Inhalte zurück


if __name__ == "__main__":
    note1, _ = add_note({'title': 'Einkaufsliste', 'description': 'Milch, Brot, Käse'})
    print("Notiz eins erstellt ✅")
    note2, _ = add_note({'title': 'Projektideen', 'description': 'Notizblock mit JSON'})
    print("Notiz zwei erstellt ✅")

    print(f"🔍 Anzahl der Notizen: {len(load_notes())}")
    list_notes()

    # Notiz bearbeiten
    edit_note(note1['id'], "Milch, Brot, Käse, Eier")

    # Notiz löschen
    delete_note(note2['id'])