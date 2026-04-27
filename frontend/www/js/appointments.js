/* BACK BUTTON */

function goBack(){
window.location.href = "home.html";
}


/* LOAD ON PAGE OPEN */

window.onload = function(){
showSelectedPet();
loadAppointments();
};


/* SHOW SELECTED PET */

function showSelectedPet(){

const selectedPetName = localStorage.getItem("selected_pet_name");

const title = document.querySelector(".title");

if(selectedPetName){
title.innerHTML = "📅 Appointments<br><small>For " + selectedPetName + "</small>";
}

}


/* OPEN ADD FORM */

function openAddForm(){

const pet_id =
localStorage.getItem("selected_pet");

const date =
prompt("Enter Date (YYYY-MM-DD):");

const time =
prompt("Enter Time (HH:MM):");

const doctor =
prompt("Enter Doctor Name:");

if(!pet_id){
alert("Please select a pet from Home first");
return;
}

if(!date || !time || !doctor){
alert("All fields required");
return;
}

addAppointment(pet_id, date, time, doctor);

}


/* ADD APPOINTMENT */

async function addAppointment(pet_id, date, time, doctor){

const token =
localStorage.getItem("token");

try{

const response = await fetch(
BASE_URL + "/api/appointments/add",
{
method:"POST",
headers:{
"Content-Type":"application/json",
"Authorization":"Bearer " + token
},
body:JSON.stringify({
pet_id:pet_id,
date:date,
time:time,
doctor:doctor
})
}
);

const data =
await response.json();

if(response.ok){

alert("Appointment request sent");
loadAppointments();

}else{

alert(data.error || "Failed");

}

}catch(error){

console.error(error);
alert("Server error");

}

}


/* LOAD APPOINTMENTS */

async function loadAppointments(){

const token =
localStorage.getItem("token");

try{

const response = await fetch(
BASE_URL + "/api/appointments/get",
{
method:"GET",
headers:{
"Authorization":"Bearer " + token
}
}
);

const appointments =
await response.json();

const list =
document.getElementById("appointments-list");

list.innerHTML = "";

if(!Array.isArray(appointments) || appointments.length === 0){

list.innerHTML = `
<div class="appointment">
No appointments found.
</div>
`;

return;
}

appointments.forEach(appt => {

const div =
document.createElement("div");

div.className = "appointment";

div.innerHTML = `
<strong>${appt.date}</strong><br>
Time: ${appt.time}<br>
Doctor: ${appt.doctor}<br>

<div class="status pending">
${appt.status || "Pending"}
</div>
`;

list.appendChild(div);

});

}catch(error){

console.error(error);
alert("Failed to load appointments");

}

}