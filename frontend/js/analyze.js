async function analyzeSentiment() {

    const review = document.getElementById("review").value;

    const response = await fetch("http://127.0.0.1:5000/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            review: review
        })
    });

    const data = await response.json();

    document.getElementById("result").innerHTML =
        "Sentiment: " + data.sentiment;
}

async function analyzeSentiment(){

    const review =
    document.getElementById("review").value;

    const response =
    await fetch(

        "http://127.0.0.1:5000/predict",

        {

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({

                review:review
            })
        }
    );

    const data =
    await response.json();

    const result =
    document.getElementById("result");

    let emoji = "";

    if(data.sentiment == "Positive"){

        emoji = "😊";
    }

    else if(data.sentiment == "Negative"){

        emoji = "😔";
    }

    else{

        emoji = "😐";
    }

    result.innerHTML =
    `${emoji} ${data.sentiment} Review`;



    let history =
    JSON.parse(
        localStorage.getItem("history")
    ) || [];

    history.push({

        review:review,

        sentiment:data.sentiment
    });

    localStorage.setItem(

        "history",

        JSON.stringify(history)
    );
    }


// const textarea =
// document.getElementById("review");

// const charCount =
// document.getElementById("charCount");

// /* CHARACTER COUNT */

// textarea.addEventListener("input", () => {

//     charCount.innerHTML =

//     `Characters: ${textarea.value.length}`;
// });


// /* ANALYZE SENTIMENT */

// async function analyzeSentiment(){

//     const review =
//     document.getElementById("review").value;

//     const loading =
//     document.getElementById("loading");

//     const result =
//     document.getElementById("result");

//     // Empty textarea check
//     if(review.trim() === ""){

//         result.innerHTML =
//         "⚠ Please enter a review";

//         result.style.color =
//         "#facc15";

//         return;
//     }

//     // Show loading
//     loading.classList.remove("hidden");

//     // Clear previous result
//     result.innerHTML = "";

//     try{

//         const response =
//         await fetch(

//             "http://127.0.0.1:5000/predict",

//             {

//                 method:"POST",

//                 headers:{
//                     "Content-Type":"application/json"
//                 },

//                 body:JSON.stringify({

//                     review:review
//                 })
//             }
//         );

//         const data =
//         await response.json();

//         // Hide loading
//         loading.classList.add("hidden");

//         let emoji = "";

//         if(data.sentiment == "Positive"){

//             emoji = "😊";

//             result.style.color =
//             "#22c55e";
//         }

//         else if(data.sentiment == "Negative"){

//             emoji = "😔";

//             result.style.color =
//             "#ef4444";
//         }

//         else{

//             emoji = "😐";

//             result.style.color =
//             "#eab308";
//         }

//         // Show result
//         result.innerHTML =
//         `${emoji} ${data.sentiment} Review`;



//         /* SAVE HISTORY */

//         let history =
//         JSON.parse(
//             localStorage.getItem("history")
//         ) || [];

//         history.push({

//             review:review,

//             sentiment:data.sentiment
//         });

//         localStorage.setItem(

//             "history",

//             JSON.stringify(history)
//         );

//     }

//     catch(error){

//         loading.classList.add("hidden");

//         result.innerHTML =
//         "❌ Error occurred";

//         result.style.color =
//         "#ffffff";

//         console.log(error);
//     }
// }