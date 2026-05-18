// document.getElementById("totalReviews").innerHTML = 120;

// document.getElementById("positiveCount").innerHTML = 80;

// document.getElementById("negativeCount").innerHTML = 40;



const historyData =
JSON.parse(
    localStorage.getItem("history")
) || [];

let positive = 0;
let negative = 0;
let neutral = 0;

historyData.forEach(item => {

    if(item.sentiment == "Positive"){

        positive++;
    }

    else if(item.sentiment == "Negative"){

        negative++;
    }

    else{

        neutral++;
    }
});

document.getElementById("positiveCount")
.innerHTML = positive;

document.getElementById("negativeCount")
.innerHTML = negative;

document.getElementById("neutralCount")
.innerHTML = neutral;

document.getElementById("totalCount")
.innerHTML = historyData.length;


const ctx =
document.getElementById("sentimentChart");

new Chart(ctx, {

    type:'doughnut',

    data:{

        labels:[
            'Positive',
            'Negative',
            'Neutral'
        ],

        datasets:[{

            data:[
                positive,
                negative,
                neutral
            ],

            backgroundColor:[

                '#22c55e',
                '#ef4444',
                '#eab308'
            ]
        }]
    }
});

// async function loadDashboard() {

//     const email = localStorage.getItem("userEmail");

//     const response = await fetch(
//         `http://127.0.0.1:5000/dashboard-data/${email}`
//     );

//     const data = await response.json();

//     document.getElementById("totalReviews").innerHTML =
//         data.total_reviews;

//     document.getElementById("positiveCount").innerHTML =
//         data.positive;

//     document.getElementById("negativeCount").innerHTML =
//         data.negative;

//     document.getElementById("neutralCount").innerHTML =
//         data.neutral;

//     const ctx =
//         document.getElementById('sentimentChart');

//     new Chart(ctx, {

//         type: 'doughnut',

//         data: {

//             labels: [
//                 'Positive',
//                 'Negative',
//                 'Neutral'
//             ],

//             datasets: [{

//                 data: [
//                     data.positive,
//                     data.negative,
//                     data.neutral
//                 ],

//                 backgroundColor: [
//                     '#22c55e',
//                     '#ef4444',
//                     '#eab308'
//                 ],

//                 borderWidth: 2
//             }]
//         },

//         options: {

//             responsive: true,

//             maintainAspectRatio: false,

//             plugins: {

//                 legend: {

//                     labels: {
//                         color: "white"
//                     }
//                 }
//             }
//         }
//     });
// }

// loadDashboard();