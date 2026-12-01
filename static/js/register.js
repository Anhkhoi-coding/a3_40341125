function validateRegistration(event) {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;
    const message = document.getElementById("register-message");

    if (!/^[A-Za-z0-9]+$/.test(username)) {
        event.preventDefault();
        message.textContent = "Use only letters and digits for the username.";
        return;
    }

    if (!/^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]{4,}$/.test(password)) {
        event.preventDefault();
        message.textContent =
            "The password must be at least 4 characters and include a letter and a digit.";
        return;
    }

    message.textContent = "";
}

document
    .getElementById("register-form")
    .addEventListener("submit", validateRegistration);
