from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from noSQLDatabase import *

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024  # 2 MB
limiter = Limiter(get_remote_address, app=app)
CORS(app, methods=["GET", "POST", "DELETE", "PATCH"])  # ← erlaubt Zugriff von JS im Browser

initialize_database()

@app.route('/notes', methods=['GET', 'POST', 'DELETE'])
@limiter.limit("10 per minute")
def handle_notes():
    if request.method == 'GET':
        return jsonify(get_section("notes"))

    elif request.method == 'POST':
        data = request.get_json()
        response, status = add_note(data, "notes")
        return jsonify(response), status

    elif request.method == 'DELETE':
        data = request.get_json()
        note_id = data.get('id')
        if not note_id:
            return jsonify({'error': 'ID fehlt'}), 400
        note = delete_note(note_id)
        if note:
            return jsonify({'message': 'Notiz in den Papierkorb verschoben'}), 200
        else:
            return jsonify({'error': 'Notiz nicht gefunden'}), 404


@app.route('/notes/<note_id>', methods=['PATCH'])
@limiter.limit("10 per minute")
def patch_note(note_id):
    data = request.get_json()
    new_title = data.get('title')
    new_content = data.get('description')

    if not Note.validate_note_data({'title': new_title, 'description': new_content}):
        return jsonify({'error': 'Ungültige Eingabe'}), 400

    updated_note, status = edit_note(note_id, new_title, new_content)
    if status == 200:
        return jsonify(updated_note), 200
    else:
        return jsonify({'error': 'Notiz nicht gefunden'}), 404


@app.route('/trash', methods=['GET', 'POST', 'DELETE'])
@limiter.limit("10 per minute")
def handle_trash_notes():
    if request.method == 'GET':
        return jsonify(get_section("trash"))

    elif request.method == 'POST':
        data = request.get_json()
        response, status = add_note(data, "trash")
        return jsonify(response), status

    elif request.method == 'DELETE':
        data = request.get_json()
        note_id = data.get('id')
        if not note_id:
            return jsonify({'error': 'ID fehlt'}), 400
        note = delete_note(note_id, "trash", "archive")
        if note:
            return jsonify({'message': 'Notiz archiviert'}), 200
        else:
            return jsonify({'error': 'Notiz nicht gefunden'}), 404


@app.route('/archive', methods=['GET', 'POST', 'DELETE'])
@limiter.limit("10 per minute")
def handle_archive_notes():
    if request.method == 'GET':
        return jsonify(get_section("archive"))

    elif request.method == 'POST':
        data = request.get_json()
        response, status = add_note(data, "archive")
        return jsonify(response), status

    elif request.method == 'DELETE':
        data = request.get_json()
        note_id = data.get('id')
        if not note_id:
            return jsonify({'error': 'ID fehlt'}), 400
        note = delete_note(note_id, "archive", None)
        if note:
            return jsonify({'message': 'Notiz gelöscht'}), 200
        else:
            return jsonify({'error': 'Notiz nicht gefunden'}), 404

if __name__ == '__main__':
    app.run(debug=True)