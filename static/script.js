window.onload = loadData;

// ADD ATTENDANCE
document.getElementById("form").addEventListener("submit", function(e) {
    e.preventDefault();

    const name = document.getElementById("name").value;
    const roll = document.getElementById("roll").value;
    const status = document.getElementById("status").value;

    fetch("/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, roll, status })
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        loadData();
    });
});


// LOAD DATA
function loadData() {
    fetch("/get")
    .then(res => res.json())
    .then(data => {
        const table = document.getElementById("data");
        table.innerHTML = "";

        data.forEach(row => {
            const tr = document.createElement("tr");

            tr.innerHTML = `
                <td>${row.name}</td>
                <td>${row.roll_no}</td>
                <td>${row.status}</td>
                <td>${row.date}</td>
                <td>
                    <button onclick="deleteData(${row.id})">Delete</button>
                    <button onclick="editData(${row.id}, '${row.name}', '${row.roll_no}', '${row.status}')">Update</button>
                </td>
            `;

            table.appendChild(tr);
        });
    });
}


// DELETE
function deleteData(id) {
    fetch(`/delete/${id}`, {
        method: "DELETE"
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        loadData();
    });
}


// UPDATE
function editData(id, name, roll, status) {
    const newName = prompt("Enter Name:", name);
    const newRoll = prompt("Enter Roll:", roll);
    const newStatus = prompt("Enter Status (Present/Absent):", status);

    fetch(`/update/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: newName,
            roll: newRoll,
            status: newStatus
        })
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        loadData();
    });
}