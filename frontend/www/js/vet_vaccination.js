function goBack(){
window.location.href = "vet.html";
}

async function addVac(){

const token = localStorage.getItem("token");

const pet_id = document.getElementById("pet").value;
const vaccine_name = document.getElementById("vac").value;

if(!pet_id || !vaccine_name){
alert("Pet ID and vaccine required");
return;
}

try{

const res = await fetch(
 BASE_URL +"/api/vaccinations/vet/add",
{
method:"POST",
headers:{
"Authorization":"Bearer " + token,
"Content-Type":"application/json"
},
body: JSON.stringify({
pet_id: pet_id,
vaccine_name: vaccine_name
})
}
);

const data = await res.json();

if(res.ok){
alert("Vaccination added");
}else{
alert(data.error || "Failed");
}

}catch(err){
console.error(err);
alert("Server error");
}
}