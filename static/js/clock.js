function updateClock() {
    const clock = document.getElementById("live-clock");
    const options = {
        weekday: "short",
        month: "short",
        day: "numeric",
        year: "numeric",
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
        timeZoneName: "short"
    };

    clock.textContent = new Date().toLocaleString(undefined, options);
}

updateClock();
setInterval(updateClock, 1000);
