// document.getElementById("loginForm")
// .addEventListener("submit", function(e) {

//     e.preventDefault();

//     alert("Login Successful");

//     window.location.href = "dashboard.html";
// });


document.getElementById("loginForm")
.addEventListener("submit", function(e){

    e.preventDefault();

    const button =
    document.querySelector("button");

    button.innerHTML =
    "Logging In...";

    button.style.opacity =
    "0.7";

    setTimeout(() => {

        window.location.href =
        "home.html";

    }, 1000);

});