let lastTimestamp = "";

function formatEvent(e) {
    if (e.action === "PUSH") {
        return `${e.author} pushed to ${e.to_branch} on ${e.timestamp}`;
    }

    if (e.action === "PULL_REQUEST") {
        return `${e.author} submitted a pull request from ${e.from_branch} to ${e.to_branch} on ${e.timestamp}`;
    }

    if (e.action === "MERGE") {
        return `${e.author} merged branch ${e.from_branch} to ${e.to_branch} on ${e.timestamp}`;
    }

    return `${e.author || "unknown"} ${e.action || ""} at ${e.timestamp}`;
}

function fetchEvents() {
    let url = "/events";
    if (lastTimestamp) {
        url += "?since=" + lastTimestamp;
    }

    fetch(url)
        .then(res => res.json())
        .then(data => {
            const list = document.getElementById("eventList");

            data.forEach(e => {
                if (!lastTimestamp || e.timestamp > lastTimestamp) {
                    const li = document.createElement("li");
                    li.textContent = formatEvent(e);
                    list.appendChild(li);
                    lastTimestamp = e.timestamp;
                }
            });
        });
}

// poll every 15 seconds
setInterval(fetchEvents, 15000);
fetchEvents();
