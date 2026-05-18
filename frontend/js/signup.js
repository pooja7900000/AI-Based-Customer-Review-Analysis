// document.getElementById("signupForm")
// .addEventListener("submit", function(e) {

//     e.preventDefault();

//     alert("Signup Successful");

//     window.location.href = "login.html";
// });

document.getElementById("signupForm")
.addEventListener("submit", function(e){

    e.preventDefault();

    const button =
    document.querySelector("button");

    button.innerHTML =
    "Creating Account...";

    button.style.opacity =
    "0.7";

    setTimeout(() => {

        window.location.href =
        "home.html";

    }, 1000);

});