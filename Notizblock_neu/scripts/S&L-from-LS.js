function save() {
    let notesAsText = JSON.stringify(allNotes.notes);
    let trashAsText = JSON.stringify(allNotes.trash);
  
    localStorage.setItem("notes", notesAsText);
    localStorage.setItem("trash", trashAsText);
}
  

function load() {
    let noteList = localStorage.getItem("notes");
    let trashList = localStorage.getItem("trash");
  
    allNotes.notes = JSON.parse(noteList);
    allNotes.trash = JSON.parse(trashList);
}