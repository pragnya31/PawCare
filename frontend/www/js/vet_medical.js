function goBack(){
window.location.href = "vet.html";
}

async function addMedical(){

const token = localStorage.getItem("token");

const pet_id = document.getElementById("pet").value;
const diagnosis = document.getElementById("diag").value;

if(!pet_id || !diagnosis){
alert("Pet ID and diagnosis required");
return;
}

try{

const res = await fetch(
 BASE_URL +"/api/medical/vet/add",
{
method:"POST",
headers:{
"Authorization":"Bearer " + token,
"Content-Type":"application/json"
},
body: JSON.stringify({
pet_id: pet_id,
diagnosis: diagnosis
})
}
);

const data = await res.json();

if(res.ok){
alert("Medical record added");
}else{
alert(data.error || "Failed");
}

}catch(err){
console.error(err);
alert("Server error");
}
}