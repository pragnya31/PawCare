// js/vet_appointments.js

function goBack() {
    window.history.back();
}

async function loadAppointments() {
    const list = document.getElementById("list");

    list.innerHTML = "<p>Loading appointments...</p>";

    const token = localStorage.getItem("token");

    if (!token) {
        list.innerHTML = "<p>Please login first.</p>";
        return;
    }

    try {
        const response = await fetch(`${BASE_URL}/appointments/vet/all`, {
            method: "GET",
            headers: {
                "Authorization": "Bearer " + token,
                "Content-Type": "application/json"
            }
        });

        const data = await response.json();

        if (!response.ok) {
            list.innerHTML = `<p>${data.error || "Failed to load appointments"}</p>`;
            return;
        }

        if (data.length === 0) {
            list.innerHTML = "<p>No appointments found.</p>";
            return;
        }

        list.innerHTML = "";

        data.forEach(appointment => {
            const card = document.createElement("div");
            card.className = "appointment-card";

card.innerHTML = `
    <h3>Pet ID: ${appointment.pet_id}</h3>
    <p><b>Owner ID:</b> ${appointment.owner_id}</p>
    <p><b>Date:</b> ${appointment.date}</p>
    <p><b>Time:</b> ${appointment.time}</p>
    <p><b>Doctor:</b> ${appointment.doctor}</p>
    <p><b>Status:</b> ${appointment.status}</p>

    <button onclick="updateAppointmentStatus('${appointment._id}', 'Approved')">
        Approve
    </button>

    <button onclick="updateAppointmentStatus('${appointment._id}', 'Rejected')">
        Reject
    </button>
`;

            list.appendChild(card);
        });

    } catch (error) {
        console.error(error);
        list.innerHTML = "<p>Server error. Could not load appointments.</p>";
    }
}

async function updateAppointmentStatus(appointmentId, status) {
    const token = localStorage.getItem("token");

    if (!token) {
        alert("Please login first.");
        return;
    }

    try {
        const response = await fetch(`${BASE_URL}/appointments/vet/update/${appointmentId}`, {
            method: "PUT",
            headers: {
                "Authorization": "Bearer " + token,
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                status: status
            })
        });

        const data = await response.json();

        if (!response.ok) {
            alert(data.error || "Failed to update appointment");
            return;
        }

        alert("Appointment " + status);
        loadAppointments();

    } catch (error) {
        console.error(error);
        alert("Server error while updating appointment.");
    }
}