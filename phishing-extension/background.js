chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {

    if (changeInfo.url) {

        const url = changeInfo.url;

        if (!url.startsWith("http")) return;
        if (url.includes("127.0.0.1")) return;

        fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        })
        .then(res => res.json())
        .then(data => {

            if (data.prediction === "Phishing Website") {

                chrome.windows.create({
                    url: chrome.runtime.getURL("warning.html"),
                    type: "popup",
                    width: 420,
                    height: 300
                });

            }

        });

    }

});