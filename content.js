
console.log("Content script loaded!");

function scrapePage() {
    const articles = document.querySelectorAll("article");

    if (articles.length > 0) {
        let allText = "";

        for (const article of articles) {
            allText += article.innerText + "\n\n";
        }

        return allText.trim();
    } else {
        return document.body.innerText;
    }
}


chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
    console.log("received message");
    if (msg.action === "news_button") {
        const text = scrapePage();
        sendResponse({article: text});
    }
})
