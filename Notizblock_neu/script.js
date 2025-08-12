allNotes = {
    "notes": [],
    "trash": [],
    "archive": [],
}

async function init() {
    await loadNotes()
    await loadNotes('trash')
    forRendering('savedNotes', 'notes')
}

// Archiv hinzufügen

function addNote() {
    let title = document.getElementById("inputTitle");
    let description = document.getElementById("inputNote");
    let note = {
        title: title.value,
        description: description.value,
    };
    saveToDatabase(note)
        .then(savedNote => {
            console.log("Gespeichert:", savedNote);
            // loadNotes(); // optional: neu laden
        })
        .catch(error => {
            console.error("Fehler beim Speichern:", error);
        });
    // allNotes.notes.push(note);
    forRendering("savedNotes", "notes")

    title.value = "";
    description.value ="";
}

function deleteNode(i) {
    allNotes.trash.splice(i, 1);
    forRendering("deletedNotes1", "trash");
}

function saveEditedNote(i) {
    const newTitle = document.getElementById(`editedTitle`).value;
    const newDesc = document.getElementById(`editedDescription`).value;

    if (newTitle !== allNotes.notes[i].title || newDesc !== allNotes.notes[i].description) {
        allNotes.notes[i].title = newTitle;
        allNotes.notes[i].description = newDesc;
        updateToDatabase(allNotes.notes[i])
    }

    hidePopUp();
}

function showTrashArea() {
    forRendering("deletedNotes1", "trash");
    document.getElementById("deletedNotes").classList.remove("d-none");
}
  
function hideTrashArea() {
    document.getElementById("deletedNotes").classList.add("d-none");
}

function moveNote(index, startKey, destinnatioKey) {
    let note = allNotes[startKey].splice(index, 1);
    allNotes[destinnatioKey].push(note[0]);
    save();
    renderAll()
}