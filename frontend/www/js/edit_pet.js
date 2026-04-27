function goBack(){

window.location.href =
"home.html"

}


/* LOAD PET DATA */

window.onload =
loadPetData


async function loadPetData(){

const token =
localStorage.getItem("token")

const pet_id =
localStorage.getItem("selected_pet_id")

try{

const response =
await fetch(
 BASE_URL +"/api/pets/get_pets",
{
method:"GET",

headers:{
"Authorization":
"Bearer " + token
}
}
)

const pets =
await response.json()

const pet =
pets.find(
p => p._id === pet_id
)

/* FILL FORM */

document
.getElementById("name")
.value = pet.name

document
.getElementById("species")
.value = pet.species

/* SPLIT AGE */

if(pet.age){

const parts =
pet.age.split(" ")

document
.getElementById("age_value")
.value = parts[0]

document
.getElementById("age_unit")
.value = parts[1]

}

}catch(error){

console.error(error)

alert("Failed to load pet")

}

}


/* UPDATE PET */

document
.getElementById("editPetForm")
.addEventListener(
"submit",
async function(e){

e.preventDefault()

const token =
localStorage.getItem("token")

const pet_id =
localStorage.getItem("selected_pet_id")

const name =
document.getElementById("name").value

const species =
document.getElementById("species").value

const age_value =
document.getElementById("age_value").value

const age_unit =
document.getElementById("age_unit").value

const age =
age_value + " " + age_unit


try{

const response =
await fetch(
"http://127.0.0.1:5000/api/pets/update/" + pet_id,
{
method:"PUT",

headers:{
"Content-Type":
"application/json",

"Authorization":
"Bearer " + token
},

body:JSON.stringify({

name:name,
species:species,
age:age

})
}
)

const data =
await response.json()

if(response.ok){

alert("Pet updated")

window.location.href =
"home.html"

}else{

alert(data.error || "Failed")

}

}catch(error){

console.error(error)

alert("Server error")

}

})