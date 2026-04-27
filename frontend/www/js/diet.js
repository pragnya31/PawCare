/* BACK BUTTON */

function goBack(){

window.location.href="home.html"

}


/* =========================
   DIET QUERY FUNCTION
========================= */

async function askDiet(){

const animal =
document.getElementById("animal").value

const condition =
document.getElementById("condition").value

const food =
document.getElementById("food").value

if(!animal || !food){

alert("Enter animal and food")
return

}

try{

const response = await fetch(
 BASE_URL +"/api/diet/check-food",
{
method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

animal:animal,
food:food,
condition:condition

})
}
)

const data =
await response.json()

const result =
document.getElementById("diet-result")

/* -------------------------
 FOOD SAFETY MESSAGE
------------------------- */

let safetyMessage = ""

if(data.food_check){

if(data.food_check.status === "danger"){

safetyMessage =
`<div class="status cancel">
🚨 ${data.food_check.message}
</div>`

}

else if(data.food_check.status === "caution"){

safetyMessage =
`<div class="status pending">
⚠️ ${data.food_check.message}
</div>`

}

else{

safetyMessage =
`<div class="status success">
✅ ${data.food_check.message}
</div>`

}

}


/* -------------------------
 DIET DISPLAY
------------------------- */

let recommended = "No data"
let avoid = "No data"

if(data.diet){

if(data.diet.recommended){

recommended =
data.diet.recommended
.map(item => `• ${item}`)
.join("<br>")

}

if(data.diet.avoid){

avoid =
data.diet.avoid
.map(item => `• ${item}`)
.join("<br>")

}

}


/* -------------------------
 FINAL DISPLAY
------------------------- */

result.innerHTML = `

<div class="appointment">

<strong>🍽 Food Safety:</strong><br>
${safetyMessage}

<br>

<strong>🥗 Recommended Foods:</strong><br>
${recommended}

<br><br>

<strong>❌ Avoid Foods:</strong><br>
${avoid}

</div>

`

}

catch(error){

console.error(error)

alert("Diet check failed")

}

}


/* =========================
 TOGGLE FOOD GUIDE
========================= */

function toggleFoodGuide(){

const section =
document.getElementById("food-guide-section")

if(section.style.display === "none"){

section.style.display = "block"

}else{

section.style.display = "none"

}

}


/* =========================
 LOAD FOOD GUIDE
========================= */

async function loadFoodGuide(){

const animal =
document.getElementById("guide-animal").value

if(!animal){

alert("Select an animal")
return

}

try{

const response =
await fetch(
`http://192.168.29.5/api/diet/food_guide/${animal}`
)

const data =
await response.json()

const result =
document.getElementById("food-guide-result")

let foods = ""

if(data.danger.length > 0){

foods =
data.danger
.map(food => `• ${food}`)
.join("<br>")

}else{

foods = "No data available"

}

result.innerHTML = `

<div class="appointment">

<strong>🚨 Foods to Avoid:</strong><br><br>

${foods}

</div>

`

}

catch(error){

console.error(error)

alert("Failed to load food guide")

}

}