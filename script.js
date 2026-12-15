
const API_URL = "http://127.0.0.1:8000";

// Message display area
const messageBox = document.createElement("div");
messageBox.id = "messageBox";
messageBox.style.padding = "12px";
messageBox.style.marginBottom = "15px";
messageBox.style.borderRadius = "8px";
messageBox.style.display = "none";
messageBox.style.fontSize = "14px";

const registerForm = document.getElementById("registerForm");
const loginForm = document.getElementById("loginForm");
const toggleText = document.getElementById("toggleText");

registerForm.parentNode.insertBefore(messageBox, registerForm);

// Show success or error message
function showMessage(message, type) {
    messageBox.textContent = message;
    messageBox.style.display = "block";

    if (type === "success") {
        messageBox.style.background = "#d4edda";
        messageBox.style.color = "#155724";
    } else {
        messageBox.style.background = "#f8d7da";
        messageBox.style.color = "#721c24";
    }
}

// Switch to Login
function showLogin(event) {
    if (event) event.preventDefault();

    registerForm.style.display = "none";
    loginForm.style.display = "flex";

    toggleText.innerHTML =
        'Don\'t have an account? <a href="#" id="showRegister">Register</a>';

    document.getElementById("showRegister")
        .addEventListener("click", showRegister);

    messageBox.style.display = "none";
}

// Switch to Register
function showRegister(event) {
    if (event) event.preventDefault();

    loginForm.style.display = "none";
    registerForm.style.display = "flex";

    toggleText.innerHTML =
        'Already have an account? <a href="#" id="showLogin">Login</a>';

    document.getElementById("showLogin")
        .addEventListener("click", showLogin);

    messageBox.style.display = "none";
}

// Handle API requests
async function sendRequest(endpoint, data) {
    const form = endpoint === "/register" ? registerForm : loginForm;
    const button = form.querySelector("button");

    try {
        button.disabled = true;
        button.textContent = "Please wait...";

        const response = await fetch(`${API_URL}${endpoint}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            let errorMessage = result.detail || "Something went wrong";

            if (Array.isArray(errorMessage)) {
                errorMessage = errorMessage.map(error => error.msg).join(", ");
            }

            showMessage(errorMessage, "error");
            return;
        }

        if (endpoint === "/register") {
            showMessage("Registration successful! Please login.", "success");
            registerForm.reset();
        }

        if (endpoint === "/login") {
            showMessage("Login successful! Redirecting...", "success");

            localStorage.setItem("accessToken", result.access_token);

            setTimeout(() => {
                window.location.href = "dashboard.html";
            }, 700);
        }

    } catch (error) {
        showMessage("Backend connection failed! Please try again.", "error");
        console.error(error);

    } finally {
        button.disabled = false;
        button.textContent = endpoint === "/register" ? "Register" : "Login";
    }
}

// Register form submission
registerForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("regEmail").value.trim();
    const password = document.getElementById("regPassword").value;

    sendRequest("/register", {
        name: name,
        email: email,
        password: password
    });
});

// Login form submission
loginForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const email = document.getElementById("loginEmail").value.trim();
    const password = document.getElementById("loginPassword").value;

    sendRequest("/login", {
        email: email,
        password: password
    });
});

// Login / Register switching
document.getElementById("showLogin")
    .addEventListener("click", showLogin);
