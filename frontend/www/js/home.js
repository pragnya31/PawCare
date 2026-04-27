function openChatbot(){
window.location.href = "chatbot.html";
}

function logout(){
localStorage.clear();
window.location.href = "login.html";
}

window.onload = function(){
console.log("HOME JS LOADED");
loadPets();
};


/* =========================
   SELECT PET
========================= */

function selectPet(petId, petName){

localStorage.setItem("selected_pet", petId);
localStorage.setItem("selected_pet_name", petName);

loadPets();

}


function getSelectedClass(petId){

const selectedPet =
localStorage.getItem("selected_pet");

if(selectedPet === petId){
return "selected-pet";
}

return "";

}


/* =========================
   LOAD PETS
========================= */

async function loadPets(){

const token = localStorage.getItem("token");
const petList = document.getElementById("pet-list");

console.log("TOKEN:", token);
console.log("PET LIST:", petList);

if(!petList){
console.error("pet-list not found");
return;
}

petList.innerHTML = `
<a href="add_pet.html" class="pet-chip">
<div class="pet-avatar add-pet">+</div>
<div class="pet-name">Add Pet</div>
</a>
`;

try{

const response = await fetch(
BASE_URL + "/api/pets/get_pets",
{
method:"GET",
headers:{
"Authorization":"Bearer " + token
}
}
);

const pets = await response.json();

console.log("GET PET RESPONSE STATUS:", response.status);
console.log("PETS RECEIVED:", pets);

if(!response.ok){
petList.innerHTML += `
<div class="appointment">
${pets.error || pets.msg || "Failed to load pets"}
</div>
`;
return;
}

if(!Array.isArray(pets) || pets.length === 0){
petList.innerHTML += `
<div class="appointment">
No pets found
</div>
`;
return;
}

pets.forEach(pet => {

petList.innerHTML += `
<div
class="pet-chip ${getSelectedClass(pet._id)}"
onclick="selectPet('${pet._id}', '${pet.name}')"
>

<div class="pet-avatar">
${pet.name ? pet.name.charAt(0).toUpperCase() : "P"}
</div>

<div class="pet-name">
${pet.name || "Pet"}<br>
<small>${pet.breed || pet.species || ""}</small>
</div>

</div>
`;

});

}catch(error){

console.error("Failed to load pets:", error);

petList.innerHTML += `
<div class="appointment">
Frontend error while loading pets
</div>
`;

}

}