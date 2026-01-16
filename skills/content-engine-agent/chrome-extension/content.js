console.log("SecondMe Content Engine: Content Script Loaded");

// Listen for messages from popup
chrome.runtime.onMessage.addListener(function (request, sender, sendResponse) {
    if (request.action === "scrap_xhs") {
        // Basic selector logic for Xiaohongshu (selectors may change!)
        try {
            const title = document.querySelector("#detail-title")?.innerText || document.title;
            const content = document.querySelector("#detail-desc")?.innerText || "";
            const images = Array.from(document.querySelectorAll(".swiper-slide span")).map(el => el.style.backgroundImage?.slice(5, -2) || "");

            const data = {
                title: title,
                content: content,
                images: images,
                url: window.location.href,
                timestamp: new Date().toISOString()
            };

            console.log("Scraped Data:", data);
            sendResponse({ status: "success", data: data });
        } catch (e) {
            console.error("Scraping error:", e);
            sendResponse({ status: "error", message: e.toString() });
        }
    }
});
