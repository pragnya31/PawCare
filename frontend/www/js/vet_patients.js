function goBack(){
window.location.href = "vet.html";
}

async function loadPatients(){

const token = localStorage.getItem("token");

const res = await fetch(
 BASE_URL +"/api/pets/vet/all",
{
headers:{ "Authorization":"Bearer "+token }
}
);

const data = await res.json();

const box = document.getElementById("patients");
box.innerHTML = "";

data.forEach(p=>{
box.innerHTML += `
<div class="appointment">
${p.name} (${p.species})<br>
Breed: ${p.breed}<br>
Age: ${p.age}
</div>
`;
});
}