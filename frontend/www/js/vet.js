data.forEach(a => {

let statusColor = "pending";

if(a.status === "Completed") statusColor = "success";
if(a.status === "Cancelled") statusColor = "cancel";

box.innerHTML += `

<div class="appointment">

<strong>Pet:</strong> ${a.pet_id}<br>
<strong>Date:</strong> ${a.date}<br>

<span class="status ${statusColor}">
${a.status || "Pending"}
</span>

<br><br>

<button onclick="updateStatus('${a._id}', 'Completed')" class="small-btn">
✔
</button>

<button onclick="updateStatus('${a._id}', 'Cancelled')" class="small-btn cancel-btn">
✖
</button>

</div>

`;

});

async function loadPatients(){

const token = localStorage.getItem("token");

try{

const response = await fetch(
 BASE_URL +"/api/pets/vet/all",
{
method: "GET",
headers: {
"Authorization": "Bearer " + token
}
}
);

const data = await response.json();

const box = document.getElementById("patients-list");
box.innerHTML = "";

if(!Array.isArray(data) || data.length === 0){
box.innerHTML = `
<div class="appointment">
No patients found
</div>
`;
return;
}

data.forEach(p => {

box.innerHTML += `
<div class="appointment">

<strong>Name:</strong> ${p.name || "-"}<br>
<strong>Species:</strong> ${p.species || "-"}<br>
<strong>Breed:</strong> ${p.breed || "-"}<br>
<strong>Age:</strong> ${p.age || "-"}<br>
<strong>Owner ID:</strong> ${p.owner_id || "-"}

</div>
`;
});

}catch(error){
console.error(error);
alert("Failed to load patients");
}
}

if(localStorage.getItem("role") !== "vet"){

alert("Access denied");

window.location.href = "login.html";

}

function logout() {
    // remove token
    localStorage.removeItem("token");

    // optional: clear other data
    localStorage.clear();

    // redirect to login page
    window.location.href = "login.html";
}

function openChatbot(){

window.location.href = "chatbot.html";

}