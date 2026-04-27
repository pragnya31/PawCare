function goBack(){
window.location.href = "vet.html";
}

async function bill(){

const token = localStorage.getItem("token");

const pet_id = document.getElementById("pet").value;
const amount = document.getElementById("amount").value;

if(!pet_id || !amount){
alert("Pet ID and amount required");
return;
}

try{

const res = await fetch(
 BASE_URL +"/api/billing/vet/add",
{
method:"POST",
headers:{
"Authorization":"Bearer " + token,
"Content-Type":"application/json"
},
body: JSON.stringify({
pet_id: pet_id,
amount: amount
})
}
);

const data = await res.json();

if(res.ok){
alert("Invoice created");
}else{
alert(data.error || "Failed");
}

}catch(err){
console.error(err);
alert("Server error");
}
}