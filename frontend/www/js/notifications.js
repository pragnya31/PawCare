window.onload = loadNotifications;

async function loadNotifications(){

const token = localStorage.getItem("token");

try{

const response = await fetch(
BASE_URL + "/api/notifications/get",
{
headers:{
"Authorization":"Bearer " + token
}
}
);

const data = await response.json();

const box = document.getElementById("notification-list");

box.innerHTML = "";

if(data.length === 0){
box.innerHTML = `
<div class="appointment">
No notifications yet
</div>
`;
return;
}

data.forEach(n => {

box.innerHTML += `
<div class="appointment">
<strong>${n.title}</strong><br>
${n.message}<br>
<small>${n.created_at}</small>
</div>
`;

});

}catch(error){
console.error(error);
alert("Failed to load notifications");
}

}