function goBack(){
window.location.href = "home.html";
}



let lastFood = "";


/* DETECT QUESTION TYPE */

function detectQuestionType(text){

text = text.toLowerCase();

if(
text.includes("diet") ||
text.includes("what should i feed") ||
text.includes("food for recovery") ||
text.includes("recovery food")
){
return "disease_diet";
}

if(
text.includes("can i give") ||
text.includes("is it safe") ||
text.includes("can my pet eat") ||
text.includes("eat") ||
text.includes("milk") ||
text.includes("chocolate")
){
return "food";
}

return "symptom";

}


/* SEND MESSAGE */

async function sendSymptoms(){

const inputField =
document.getElementById("userInput");

const animal =
document.getElementById("animalType").value;

const userText =
inputField.value.trim();

if(userText === ""){
return;
}

addMessage(userText, "user");

inputField.value = "";

const questionType =
detectQuestionType(userText);

try{

let url = "";
let bodyData = {};


if(questionType === "symptom"){

const symptoms =
userText
.split(",")
.map(s => s.trim().toLowerCase());

url =
 BASE_URL +"/predict";

bodyData = {
animal: animal,
symptoms: symptoms
};

}


else if(questionType === "food"){

const cleanText =
userText
.replace("?", "")
.replace(".", "")
.toLowerCase();

const words =
cleanText.split(" ");

lastFood =
words[words.length - 1];

url =
 BASE_URL +"/api/diet/check-food";

bodyData = {
animal: animal,
food: lastFood,
condition: ""
};

}


else if(questionType === "disease_diet"){

const cleanText =
userText
.replace("?", "")
.replace(".", "")
.toLowerCase();

const words =
cleanText.split(" ");

const disease =
words[words.length - 1];

url =
 BASE_URL +"/api/diet/disease-diet";

bodyData = {
disease: disease
};

}


const response =
await fetch(url, {
method: "POST",
headers: {
"Content-Type": "application/json"
},
body: JSON.stringify(bodyData)
});

const data =
await response.json();

displayResults(data, questionType);

}

catch(error){

console.error(error);

addMessage(
"Sorry, I could not connect to the server right now.",
"bot"
);

}

}


/* DISPLAY RESULTS */

function displayResults(data, type){

/* SYMPTOM RESULT */

if(type === "symptom"){

const predictions =
data.predictions || data.ai_result || [];

if(predictions.length === 0){
addMessage("No prediction available.", "bot");
return;
}

let message =
"<strong>Possible Diseases:</strong><br><br>";

predictions.forEach((p, index) => {

message +=
`${index + 1}. <strong>${p.disease || p.condition}</strong><br>`;

if(p.confidence){
message += `Confidence: ${p.confidence}<br>`;
}

if(p.severity){
message += `Severity: ${p.severity}<br>`;
}

if(p.alert){
message += `${p.alert}<br>`;
}

message += "<br>";

});

addMessage(message, "bot");

}


/* FOOD RESULT */

else if(type === "food"){

let message =
"<strong>Food Safety:</strong><br>";

let food =
lastFood.toLowerCase();

let recommended =
data.diet?.recommended || [];

let avoid =
data.diet?.avoid || [];

let foodCheck =
data.food_check || data;

/* conflict handling */
if(avoid.map(i => i.toLowerCase()).includes(food)){

message +=
`⚠️ <b>${food}</b> is NOT recommended for your pet.<br><br>`;

}
else if(foodCheck.message){

message +=
`${foodCheck.message}<br><br>`;

}
else{

message +=
"No food safety data available.<br><br>";

}

if(recommended.length > 0){

message +=
"<strong>Recommended:</strong><br>";

recommended.forEach(item => {
message += `• ${item}<br>`;
});

}

if(avoid.length > 0){

message +=
"<br><strong>Avoid:</strong><br>";

avoid.forEach(item => {
message += `• ${item}<br>`;
});

}

addMessage(message, "bot");

}


/* DIET RESULT */

else if(type === "disease_diet"){

let message =
"<strong>Recommended Foods:</strong><br>";

if(data.recommended && data.recommended.length > 0){

data.recommended.forEach(item => {
message += `• ${item}<br>`;
});

}else{
message += "No specific recommendation found.<br>";
}

message +=
"<br><strong>Avoid:</strong><br>";

if(data.avoid && data.avoid.length > 0){

data.avoid.forEach(item => {
message += `• ${item}<br>`;
});

}else{
message += "No specific avoid list found.<br>";
}

if(data.tip){
message += `<br>${data.tip}`;
}

addMessage(message, "bot");

}

}


/* ADD MESSAGE */

function addMessage(text, type){

const chatBox =
document.getElementById("chatBox");

const div =
document.createElement("div");

div.className =
type === "user"
? "user-message"
: "bot-message";

div.innerHTML = text;

chatBox.appendChild(div);

chatBox.scrollTop =
chatBox.scrollHeight;

}