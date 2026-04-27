const API_URL =  BASE_URL +"/api/users/register";

/* ROLE SELECT */

function selectRole(role, element){

document.getElementById("role").value = role;

document.querySelectorAll(".role-btn")
.forEach(btn => btn.classList.remove("active"));

element.classList.add("active");

}


/* REGISTER */

document
.getElementById("registerForm")
.addEventListener("submit", async function(e){

e.preventDefault();

const name =
document.getElementById("name").value;

const email =
document.getElementById("email").value;

const password =
document.getElementById("password").value;

const confirmPassword =
document.getElementById("confirmPassword").value;

const role =
document.getElementById("role").value;


/* VALIDATION */

if(!role){
alert("Please select role");
return;
}

if(password !== confirmPassword){
alert("Passwords do not match ❌");
return;
}


/* API CALL */

try{

const response = await fetch(API_URL,{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
name,
email,
password,
role
})

});

const data = await response.json();

if(response.ok){

alert("Registered successfully ✅");

window.location.href = "login.html";

}else{

alert(data.error || "Registration failed");

}

}catch(error){

console.error(error);
alert("Server error");

}

});