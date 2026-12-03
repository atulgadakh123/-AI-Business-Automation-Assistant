const API_URL = "https://ai-business-automation-assistant-sksb.onrender.com";
//const API_URL = "http://127.0.0.1:8000/auth";

// Page Switching
const registerPage = document.getElementById("register-page");
const loginPage = document.getElementById("login-page");

document.getElementById("show-login").addEventListener("click", function(e) {
    e.preventDefault();
    registerPage.style.display = "none";
    loginPage.style.display = "block";
});

document.getElementById("show-register").addEventListener("click", function(e) {
    e.preventDefault();
    loginPage.style.display = "none";
    registerPage.style.display = "block";
});


// Register
document.getElementById("register-form").addEventListener("submit", async function(e) {
    e.preventDefault();

    const userData = {
        full_name: document.getElementById("full_name").value,
        email: document.getElementById("register-email").value,
        password: document.getElementById("register-password").value,
        role: document.getElementById("register-role").value
    };

    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(userData)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Registration failed");
            return;
        }

        alert("Registration successful");
        document.getElementById("register-form").reset();

        registerPage.style.display = "none";
        loginPage.style.display = "block";

    } catch (error) {
        alert("Server connection failed");
        console.error(error);
    }
});


// Login
document.getElementById("login-form").addEventListener("submit", async function(e) {
    e.preventDefault();

    const loginData = {
        email: document.getElementById("login-email").value,
        password: document.getElementById("login-password").value
    };

    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(loginData)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Login failed");
            return;
        }

        localStorage.setItem("access_token", result.access_token);
        localStorage.setItem("user", JSON.stringify(result.user));
 window.location.href = "dashboard.html";
        alert("Login successful");

       

    } catch (error) {
        alert("Server connection failed");
        console.error(error);
    }
});
