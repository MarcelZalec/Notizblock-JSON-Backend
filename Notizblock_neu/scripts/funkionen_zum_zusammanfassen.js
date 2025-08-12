/**
 * Render the given array in the container with the id
 * 
 * @param {string} id 
 * @param {string} array 
 */
function forRendering(id, array) {
    let container = document.getElementById(id);
    container.innerHTML = "";

    if (!allNotes[array]) {
        console.warn(`⚠️ Array "${array}" nicht gefunden in allNotes.`);
        return;
    }

    for (let i = 0; i < allNotes[array].length; i++) {
        container.innerHTML += renderHtml(i, array);   
    }
}

function renderAll() {
    const sections = {
        "savedNotes": "notes",
        "deletedNotes1": "trash",
        "archivedNotes1": "archive"
    };

    for (let id in sections) {
        forRendering(id, sections[id]);
    }
}

function renderHtml(i, array) {
    if (array == "notes") {
        return renderNoteHtml(i);
    } else if(array == "archive"){
        return renderArchivHtml(i);
    } else {
        return renderTrashHtml(i);
    }
}