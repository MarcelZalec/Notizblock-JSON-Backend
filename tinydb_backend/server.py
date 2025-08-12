from flask import Flask, request, jsonify
from flask_cors import CORS
from tinydb import TinyDB
from tinydb.storages import JSONStorage
from tinydb.middlewares import CachingMiddleware
from tinydb_serialization import SerializationMiddleware
from classes import *
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from noSQLDatabase import *


# Middleware mit JSONStorage
storage = SerializationMiddleware(PrettyJSONStorage)
storage.register_serializer(DatetimeSerializer(), 'Datetime')  # ← wichtig!

# Formatierte Ausgabe aktivieren
storage.WRITE_MODE = {'indent': 4}

# Datenbank initialisieren
db = TinyDB('notizen.json', storage=storage)
notes_table = db.table('notes')  # statt _default
trash_table = db.table('trash')
archive_table = db.table('archive')

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024  # 2 MB
limiter = Limiter(get_remote_address, app=app)
CORS(app)  # ← erlaubt Zugriff von JS im Browser

@app.route('/notes', methods=['GET', 'POST', 'DELETE'])
@limiter.limit("10 per minute")
def handle_notes():
    if request.method == 'GET':
        return jsonify(notes_table.all())

    elif request.method == 'POST':
        data = request.get_json()
        response, status = add_note(data, notes_table)
        return jsonify(response), status

    elif request.method == 'DELETE':
        data = request.get_json()
        note_id = data.get('id')
        if not note_id:
            return jsonify({'error': 'ID fehlt'}), 400
        note = notes_table.get(note_id)
        if note:
            trash_table.insert(note)
            notes_table.remove(note_id)
            return jsonify({'message': 'Notiz in den Papierkorb verschoben'}), 200
        else:
            return jsonify({'error': 'Notiz nicht gefunden'}), 404


@app.route('/trash', methods=['GET', 'POST', 'DELETE'])
@limiter.limit("10 per minute")
def handle_trash_notes():
    if request.method == 'GET':
        return jsonify(trash_table.all())

    elif request.method == 'POST':
        data = request.get_json()
        response, status = add_note(data, trash_table)
        return jsonify(response), status

    elif request.method == 'DELETE':
        data = request.get_json()
        note_id = data.get('id')
        if not note_id:
            return jsonify({'error': 'ID fehlt'}), 400
        note = trash_table.get(note_id)
        if note:
            archive_table.insert(note)
            trash_table.remove(note_id)
            return jsonify({'message': 'Notiz archiviert'}), 200
        else:
            return jsonify({'error': 'Notiz nicht gefunden'}), 404


@app.route('/archive', methods=['GET', 'POST', 'DELETE'])
@limiter.limit("10 per minute")
def handle_archive_notes():
    if request.method == 'GET':
        return jsonify(archive_table.all())

    elif request.method == 'POST':
        data = request.get_json()
        response, status = add_note(data, archive_table)
        return jsonify(response), status

    elif request.method == 'DELETE':
        data = request.get_json()
        note_id = data.get('id')
        if not note_id:
            return jsonify({'error': 'ID fehlt'}), 400
        note = trash_table.get(note_id)
        if note:
            ## archive_table.insert(note)
            archive_table.remove(note_id)
            return jsonify({'message': 'Notiz gelöscht'}), 200
        else:
            return jsonify({'error': 'Notiz nicht gefunden'}), 404

if __name__ == '__main__':
    app.run(debug=True)
