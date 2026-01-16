// State
let currentTab = 'idea';
let pageInfo = { title: '', url: '' };

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Get current tab info
    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        if (tabs[0]) {
            pageInfo.title = tabs[0].title;
            pageInfo.url = tabs[0].url;

            // Pre-fill web section
            document.getElementById('web-title').value = pageInfo.title;
            document.getElementById('web-url').textContent = pageInfo.url;
        }
    });

    // Tab switching
    document.querySelectorAll('.tab').forEach(tab => {
        tab.addEventListener('click', () => {
            // Update UI
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            document.querySelectorAll('.section').forEach(s => s.classList.add('hidden'));
            const type = tab.dataset.tab;
            currentTab = type;

            // Show relevant section (mapping generic types to specific IDs if needed, but here simple)
            if (type === 'bookmark') {
                document.getElementById('bookmark-section').classList.remove('hidden');
            } else if (type === 'task') {
                document.getElementById('task-section').classList.remove('hidden');
                setTimeout(() => document.getElementById('task-content').focus(), 100);
            } else {
                document.getElementById('idea-section').classList.remove('hidden');
                setTimeout(() => document.getElementById('idea-content').focus(), 100);
            }
        });
    });

    // Capture button
    document.getElementById("captureBtn").addEventListener("click", handleCapture);
});

async function handleCapture() {
    const status = document.getElementById("status");
    status.textContent = "Sending...";

    let content = "";
    let source = pageInfo.url;

    if (currentTab === 'idea') {
        content = document.getElementById('idea-content').value;
    } else if (currentTab === 'task') {
        content = document.getElementById('task-content').value;
    } else if (currentTab === 'bookmark') {
        content = document.getElementById('web-title').value;
        // For bookmarks, content is the title, source is the URL
    }

    if (!content.trim()) {
        status.textContent = "Please enter some content.";
        return;
    }

    const data = {
        type: currentTab,
        content: content,
        source: source
    };

    // Cloud Brain URL
    const API_URL = "https://secondme-brain-547318332290.us-central1.run.app/api/capture";

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            status.textContent = "Saved to SecondMe!";
            status.style.color = "green";
            setTimeout(() => window.close(), 1000);
        } else {
            status.textContent = "Server Error: " + response.status;
            status.style.color = "red";
        }
    } catch (error) {
        console.error(error);
        status.textContent = "Failed to connect to Local Brain (is it running?)";
        status.style.color = "red";
    }
}
