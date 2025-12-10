console.log("Popup script loaded");

document.getElementById("news_button").addEventListener("click", () => {
    console.log("popup button clicked");
    chrome.tabs.query({active: true, currentWindow: true}, (tabs) => {
        console.log("active tab:", tabs[0].id);
        chrome.tabs.sendMessage(tabs[0].id, {action: "news_button"}, async (res) => {
            if (!res || !res.article) {
                console.error("No article text received!");
                document.getElementById("No_article").textContent = "No articlce found";
                return;
            }

            console.log("article:", res.article);

            try {
                const response = await fetch(
                    "http://127.0.0.1:8000/models",
                    {
                        method: "POST",
                        headers: {"Content-Type": "application/json"},
                        body: JSON.stringify({ text: res.article})
                    }
                );
                console.log("raw response:", response);
                const data = await response.json();
                console.log("Backend response: ", data);
                document.getElementById("bias").textContent = data.bias;
                displaySummary(data.bullet_points);
            } catch (err) {
                console.log("error", err);
            }
        });
    });
});

function displaySummary(points) {
  const ul = document.createElement('ul');
  points.forEach(point => {
    const li = document.createElement('li');
    li.textContent = point.replace(/^- /, '').trim();
    ul.appendChild(li);
  });

  const summaryContainer = document.getElementById('bullet_points');
  summaryContainer.innerHTML = '';
  summaryContainer.appendChild(ul);
}