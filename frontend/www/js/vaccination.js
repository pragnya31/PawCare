/* BACK BUTTON */

function goBack(){
window.location.href = "home.html";
}


function openChatbot(){
window.location.href = "chatbot.html";
}


/* PAGE LOAD */

window.onload = function(){

showSelectedPet();
loadVaccinations();

};


/* SHOW SELECTED PET */

function showSelectedPet(){

const selectedPetName =
localStorage.getItem("selected_pet_name");

const box =
document.getElementById("selectedPetBox");

if(!box){
return;
}

if(selectedPetName){
box.innerHTML = "🐾 Selected Pet: " + selectedPetName;
}else{
box.innerHTML = "⚠️ No pet selected. Please select a pet from Home.";
}

}


/* LOAD VACCINATIONS */

async function loadVaccinations(){

const token =
localStorage.getItem("token");

const pet_id =
localStorage.getItem("selected_pet");

if(!token){

alert("Login required");
window.location.href = "login.html";
return;

}

if(!pet_id){

alert("Please select a pet first from Home");
return;

}

try{

const response = await fetch(
BASE_URL + "/api/vaccinations/get/" + pet_id,
{
method:"GET",
headers:{
"Authorization":"Bearer " + token
}
}
);

if(response.status === 401){

alert("Session expired. Login again.");
localStorage.clear();
window.location.href = "login.html";
return;

}

const data =
await response.json();

const list =
document.getElementById("vaccination-list");

list.innerHTML = "";

if(!Array.isArray(data) || data.length === 0){

list.innerHTML = `
<div class="appointment">
No vaccinations found for this pet.
</div>
`;

return;

}

data.forEach(v => {

const div =
document.createElement("div");

div.className = "appointment";

div.innerHTML = `
<strong>${v.vaccine_name}</strong><br>
Last Given: ${v.last_given_date || "N/A"}<br>
Next Due: ${v.next_due_date || "N/A"}
`;

list.appendChild(div);

});

}catch(error){

console.error(error);
alert("Failed to load vaccinations");

}

}


/* ADD VACCINATION */

async function addVaccination(){

const token =
localStorage.getItem("token");

const pet_id =
localStorage.getItem("selected_pet");

if(!token){

alert("Login required");
window.location.href = "login.html";
return;

}

if(!pet_id){

alert("Please select a pet first from Home");
return;

}

const vaccine_name =
document.getElementById("vaccine_name").value;

const last_given =
document.getElementById("last_given").value;

const next_due =
document.getElementById("next_due").value;

if(!vaccine_name){

alert("Vaccine name required");
return;

}

try{

const response = await fetch(
BASE_URL + "/api/vaccinations/add",
{
method:"POST",
headers:{
"Content-Type":"application/json",
"Authorization":"Bearer " + token
},
body:JSON.stringify({
pet_id:pet_id,
vaccine_name:vaccine_name,
last_given_date:last_given,
next_due_date:next_due
})
}
);

if(response.status === 401){

alert("Session expired. Login again.");
localStorage.clear();
window.location.href = "login.html";
return;

}

const data =
await response.json();

if(response.ok){

alert("Vaccination added");

document.getElementById("vaccine_name").value = "";
document.getElementById("last_given").value = "";
document.getElementById("next_due").value = "";

loadVaccinations();

}else{

alert(data.error || "Failed");

}

}catch(error){

console.error(error);
alert("Server error");

}

}