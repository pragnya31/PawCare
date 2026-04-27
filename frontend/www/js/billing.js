function goBack(){

window.location.href="home.html"

}


/* CREATE INVOICE */

async function createInvoice(){

const token =
localStorage.getItem("token")

const pet_id =
localStorage.getItem("selected_pet_id")

const services =
document.getElementById("services").value

const amount =
document.getElementById("amount").value


if(!pet_id){

alert("Select pet first")

return

}

if(!amount){

alert("Enter amount")

return

}

try{

const response = await fetch(
BASE_URL+"/api/billing/create",
{
method:"POST",

headers:{
"Content-Type":"application/json",
"Authorization":
"Bearer " + token
},

body:JSON.stringify({

pet_id:pet_id,
services:services,
amount:amount

})
}
)

const data =
await response.json()

if(response.ok){

alert("Invoice created")

}else{

alert(data.error || "Failed")

}

}catch(error){

console.error(error)

alert("Server error")

}

}



/* LOAD INVOICES */

async function loadInvoices(){

const token =
localStorage.getItem("token")

try{

const response = await fetch(
"http://127.0.0.1:5000/api/billing/get",
{
method:"GET",

headers:{
"Authorization":
"Bearer " + token
}
}
)

const invoices =
await response.json()

const list =
document.getElementById("billing-list")

list.innerHTML = ""

invoices.forEach(inv => {

const div =
document.createElement("div")

div.className =
"appointment"

div.innerHTML = `

<strong>Date:</strong>
${inv.date}<br>

<strong>Services:</strong>
${inv.services || "-"}<br>

<strong>Amount:</strong>
₹${inv.amount}<br>

<strong>Status:</strong>
${inv.status}

`

list.appendChild(div)

})

}catch(error){

console.error(error)

alert("Failed to load invoices")

}

}