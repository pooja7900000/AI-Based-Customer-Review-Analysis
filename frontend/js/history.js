const historyData =
JSON.parse(
    localStorage.getItem("history")
) || [];

const table =
document.getElementById("historyTable");

historyData.forEach(item => {

    table.innerHTML += `

    <tr>

        <td>${item.review}</td>

        <td>${item.sentiment}</td>

    </tr>

    `;
});