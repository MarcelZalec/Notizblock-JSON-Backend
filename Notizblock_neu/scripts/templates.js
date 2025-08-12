function renderNoteHtml(i) {
    return /*html*/`
      <div class="note">
        <span class="titleUnderline">${allNotes.notes[i].title}</span>
        <div class="border-line"></div>
        <span class="description">${allNotes.notes[i].description}</span>
        <div class="delete">
            <img onclick="deleteNotes('${allNotes.notes[i].id}', 'notes')" src="./assets/imgs/Trash.jpg" alt="Delete" title="Löschen">
            <div onclick="editNote(${i})"><span>edit</span></div>
        </div>
      </div>  
    `;
}
function renderArchivHtml(i) {
    return /*html*/`
      <div class="note">
        <span class="titleUnderline">${allNotes.archiv[i].title}</span>
        <div class="border-line"></div>
        <span class="description">${allNotes.archiv[i].description}</span>
        <div class="delete">
            <img onclick="moveNote(${i}, 'archiv', 'trash')" src="./assets/imgs/restore.jpg" alt="Restore" title="Wiederherstellen">
            <img onclick="moveNote(${i}, 'archiv', 'notes')" src="./assets/imgs/Trash.jpg" alt="Delete icon" title="Permanent Löschen">
        </div>
      </div>  
    `;
}
function renderTrashHtml(i) {
    return /*html*/`
      <div class="note">
        <span class="titleUnderline">${allNotes.trash[i].title}</span>
        <div class="border-line"></div>
        <span class="description">${allNotes.trash[i].description}</span>
        <div class="delete">
            <img onclick="moveNote(${i}, 'trash', 'notes')" src="./assets/imgs/restore.jpg" alt="Restore" title="Wiederherstellen">
            <img onclick="deleteNode(${i})" src="./assets/imgs/Trash.jpg" alt="Delete icon" title="Permanent Löschen">
        </div>
      </div>  
    `;
}

function editNote(i) {
    document.getElementById("editPopUpCont").classList.remove("d-none");
    editCont = document.getElementById("editPopUp");
    editCont.innerHTML = editNotesHTML(i);
}

function editNotesHTML(i) {
    let tempNote = {...allNotes.notes[i]};
    return /*html*/`
        <div class="column">
            <span>Title:</span>
            <input class="noteTitlePopUp" type="text" id="editedTitle" value="${tempNote.title}">
        </div>
        <div class="column">
            <span>Description:</span>
            <textarea class="inputFieldPopUp" id="editedDescription">${tempNote.description}</textarea>
        </div>
        <div><button onclick="saveEditedNote(${i})">save</button></div>
    `;
}

function hidePopUp() {
    document.getElementById("editPopUpCont").classList.add("d-none");
}

function stopEvent(event) {
    event.stopPropagation();
}