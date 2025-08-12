function saveToDatabase(note, endpoint = 'notes') {
    return fetch(`http://localhost:5000/${endpoint}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(note)
    })
    .then(res => res.json());
}

async function loadNotes(endpoint = 'notes') {
    await fetch(`http://localhost:5000/${endpoint}`)
        .then(res => res.json())
        .then(data => {
            const notesArray = Object.entries(data).map(([id, note]) => ({
                id: id,
                ... note
            }));
            allNotes[endpoint] = (notesArray);  // 👈 speichert unter dem Endpunkt-Namen
        })
        .catch(error => {
            console.error("❌ Fehler beim Laden:", error);
        });
}

async function deleteNotes(id, endpoint = 'notes') {
    try {
        const response = await fetch(`http://localhost:5000/${endpoint}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ id })
        });

        if (!response.ok) {
            const error = await response.json();
            console.error("Fehler beim Löschen:", error);
        } else {
            console.log("Notiz erfolgreich gelöscht");
        }
    } catch (err) {
        console.error("Netzwerkfehler:", err);
    }
}

function updateToDatabase(note, endpoint = 'notes') {
    const { id, ...noteData } = note;
    try {
        return fetch(`http://localhost:5000/${endpoint}/${id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(noteData)
        })
        .then(res => res.json());
    } catch (error) {
        console.error("❌ Fehler beim hochladen:", error);
    }
}