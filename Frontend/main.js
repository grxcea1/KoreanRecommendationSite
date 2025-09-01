//need to work on this
document.getElementById("search-button").addEventListener("click", function () {
    const query = document.getElementById("search-bar").value;

    if (query) {
        fetch(`http://127.0.0.1:5000/search?kdrama=${encodeURIComponent(query)}`)
            .then(response => response.json())
            .then(data => {
                const resultsDiv = document.getElementById("results");
                resultsDiv.innerHTML = "";  // Clear previous results

                if (data.recommendations) {
                    const list = document.createElement("ul");
                    data.recommendations.forEach(rec => {
                        const listItem = document.createElement("li");
                        listItem.textContent = rec;
                        list.appendChild(listItem);
                    });
                    resultsDiv.appendChild(list);
                } else if (data.message) {
                    resultsDiv.textContent = data.message;
                } else {
                    resultsDiv.textContent = "An error occurred. Please try again.";
                }
            })
            .catch(error => {
                console.error("Error:", error);
                document.getElementById("results").textContent = "Failed to fetch recommendations.";
            });
    } else {
        alert("Please enter a K-Drama to search.");
    }
});
