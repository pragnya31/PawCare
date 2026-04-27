setTimeout(function(){

const role =
localStorage.getItem("role")

const redirectPage =
localStorage.getItem("redirect_after_loading")

if(redirectPage){

window.location.href = redirectPage
return

}

if(role === "vet"){

window.location.href = "vet.html"

}else{

window.location.href = "home.html"

}

}, 1500)