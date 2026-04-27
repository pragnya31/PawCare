/* ADD PET FORM */

document
.getElementById("addPetForm")
.addEventListener(
"submit",
async function(e){

e.preventDefault()

const token =
localStorage.getItem("token")

/* GET VALUES */

const name =
document.getElementById("name").value

const species =
document.getElementById("species").value

const breed =
document.getElementById("breed").value   // ✅ NEW

const age_value =
document.getElementById("age_value").value

const age_unit =
document.getElementById("age_unit").value

const age =
age_value + " " + age_unit


if(!name || !species || !age_value){

alert("All fields required")
return

}

try{

const response =
await fetch(
BASE_URL+"/api/pets/add_pet",
{
method:"POST",

headers:{
"Content-Type":"application/json",
"Authorization":"Bearer " + token
},

body:JSON.stringify({

name:name,
species:species,
breed:breed,   // ✅ NEW
age:age

})
}
)

const data =
await response.json()

if(response.ok){

alert("Pet added successfully")

window.location.href =
"home.html"

}else{

alert(
data.error ||
data.msg ||
"Failed to add pet"
)

}

}catch(error){

console.error(error)
alert("Server error")

}

})
