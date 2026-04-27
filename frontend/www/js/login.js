const API_URL =  BASE_URL +"/api/users/login";


function selectRole(role, element){

document.getElementById("role").value = role;

document.querySelectorAll(".role-btn")
.forEach(btn => btn.classList.remove("active"));

element.classList.add("active");

}


/* =========================
   LOGIN SUBMIT
========================= */

document
.getElementById("loginForm")
.addEventListener("submit", async function(e){

e.preventDefault();

const email = document.getElementById("email").value;
const password = document.getElementById("password").value;
const selectedRole = document.getElementById("role").value;


/* 🚨 Role must be selected */

if(!selectedRole){
alert("Please select a role");
return;
}

try {

const response = await fetch(API_URL, {
method: "POST",
headers: {
"Content-Type": "application/json"
},
body: JSON.stringify({
email: email,
password: password
})
});

const data = await response.json();


/* ❌ LOGIN FAILED */

if(!response.ok){
alert(data.error || "Login failed");
return;
}


/* ❌ WRONG ROLE SELECTED */

if(data.role !== selectedRole){
alert("You selected wrong role for this account");
return;
}


/* ✅ SAVE TOKEN + ROLE */

localStorage.setItem("token", data.token);
localStorage.setItem("role", data.role);


/* ✅ SAVE REDIRECT TARGET FOR LOADING PAGE */

if(data.role === "vet"){
localStorage.setItem("redirect_after_loading", "vet.html");
}else{
localStorage.setItem("redirect_after_loading", "home.html");
}


/* ✅ GO TO LOADING PAGE */

window.location.href = "loading.html";

}
catch(error){

console.error(error);
alert("Server error: " + error.message);

}

});