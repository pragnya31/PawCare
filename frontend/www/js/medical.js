function goBack(){

window.location.href="home.html"

}


/* ADD MEDICAL RECORD */

async function addMedical(){

const token =
localStorage.getItem("token")

const pet_id =
document.getElementById("pet_id").value

const visit_date =
document.getElementById("visit_date").value

const symptoms =
document.getElementById("symptoms").value

const diagnosis =
document.getElementById("diagnosis").value

const treatment =
document.getElementById("treatment").value

const vet_name =
document.getElementById("vet_name").value


if(!pet_id || !diagnosis){

alert("Pet ID and Diagnosis required")
return

}

try{

const response = await fetch(
 BASE_URL +"/api/medical/add",
{
method:"POST",

headers:{
"Content-Type":"application/json",
"Authorization":"Bearer " + token
},

body:JSON.stringify({

pet_id:pet_id,
visit_date:visit_date,
symptoms:symptoms,
diagnosis:diagnosis,
treatment:treatment,
vet_name:vet_name

})
}
)

const data = await response.json()

if(response.ok){

alert("Medical record added")

}else{

alert(data.error || "Failed")

}

}catch(error){

console.error(error)

alert("Server error")

}

}



/* LOAD MEDICAL RECORDS */

async function loadMedical(){

const token =
localStorage.getItem("token")

const pet_id =
localStorage.getItem("selected_pet_id")

if(!pet_id){

alert("Enter Pet ID first")
return

}

try{

const response = await fetch(
"http://127.0.0.1:5000/api/medical/get/" + pet_id,
{
method:"GET",

headers:{
"Authorization":"Bearer " + token
}
}
)

const records =
await response.json()

const list =
document.getElementById("medical-list")

list.innerHTML = ""

records.forEach(rec => {

const div =
document.createElement("div")

div.className =
"appointment"

div.innerHTML = `

<strong>Date:</strong> ${rec.visit_date || "-"}<br>

<strong>Symptoms:</strong> ${rec.symptoms || "-"}<br>

<strong>Diagnosis:</strong> ${rec.diagnosis}<br>

<strong>Treatment:</strong> ${rec.treatment || "-"}<br>

<strong>Vet:</strong> ${rec.vet_name || "-"}

`

list.appendChild(div)

})

}catch(error){

console.error(error)

alert("Failed to load records")

}

}