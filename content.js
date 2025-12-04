
console.log("Content script loaded!");

function scrapePage() {
    const article = document.querySelector("article");

    if (article) {
        return article.innerText;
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
