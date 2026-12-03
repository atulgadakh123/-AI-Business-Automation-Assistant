const API_URL = "https://ai-business-automation-assistant-sksb.onrender.com";
//const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");
const user = JSON.parse(localStorage.getItem("user") || "{}");

const isAdmin = user.role === "admin";

// Login Check
if (!token || !user.role) {
    window.location.href = "index.html?login";
}

// Admin / User Dashboard
if (isAdmin) {
    document.getElementById("admin-section").style.display = "block";
} else {
    document.getElementById("admin-section").style.display = "none";
}

// Authorization Header
function getHeaders() {
    return {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${localStorage.getItem("access_token")}`
    };
}


// 1. Create Lead
document.getElementById("lead-form").addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = {
        full_name: document.getElementById("full_name").value.trim(),
        email: document.getElementById("email").value.trim(),
        phone: document.getElementById("phone").value.trim(),
        company_name: document.getElementById("company_name").value.trim(),
        requirement: document.getElementById("requirement").value.trim()
    };

    try {
        const response = await fetch(`${API_URL}/leads/create`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Lead submission failed");
            return;
        }

        alert("Form submitted successfully!");

        e.target.reset();

        if (isAdmin) {
            getAllLeads();
        }

    } catch (error) {
        alert("Server connection failed");
    }
});


// 2. Get All Leads
async function getAllLeads() {

    if (!isAdmin) return;

    try {
        const response = await fetch(`${API_URL}/leads/`, {
            headers: getHeaders()
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Unable to get leads");
            return;
        }

        displayLeads(result);

    } catch (error) {
        alert("Server connection failed");
    }
}

if (isAdmin) {
    document.getElementById("get-all-leads")
        .addEventListener("click", getAllLeads);

    getAllLeads();
}


// 3. Search Lead By ID
if (isAdmin) {
    document.getElementById("search-lead").addEventListener("click", async () => {

        const id = document.getElementById("search-lead-id").value;

        if (!id) {
            alert("Enter Lead ID");
            return;
        }

        try {
            const response = await fetch(`${API_URL}/leads/${id}`, {
                headers: getHeaders()
            });

            const result = await response.json();

            if (!response.ok) {
                alert(result.detail || "Lead not found");
                return;
            }

            displayLeads([result]);

        } catch (error) {
            alert("Server connection failed");
        }
    });
}


// 4. Total Leads
if (isAdmin) {
    document.getElementById("total-leads").addEventListener("click", async () => {

        try {
            const response = await fetch(`${API_URL}/leads/count`, {
                headers: getHeaders()
            });

            const result = await response.json();

            if (!response.ok) {
                alert(result.detail || "Unable to get total leads");
                return;
            }

            const total = typeof result === "number"
                ? result
                : result.total ?? result.total_leads;

            alert(`Total Leads: ${total}`);

        } catch (error) {
            alert("Server connection failed");
        }
    });
}


// 5. Display Leads
function displayLeads(leads) {

    const tableBody = document.getElementById("leads-table-body");

    tableBody.innerHTML = "";

    leads.forEach(item => {

        const row = document.createElement("tr");

        const values = [
            item.id,
            item.full_name,
            item.email,
            item.phone,
            item.company_name || "",
            item.requirement
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value ?? "";
            row.appendChild(cell);
        });

        const actionCell = document.createElement("td");

        const updateButton = document.createElement("button");
        updateButton.textContent = "Update";
        updateButton.onclick = function () {
            editLead(this, item.id);
        };

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.onclick = function () {
            deleteLead(item.id);
        };

        actionCell.appendChild(updateButton);
        actionCell.appendChild(deleteButton);

        row.appendChild(actionCell);
        tableBody.appendChild(row);
    });
}


// 6. Update Lead
function editLead(button, id) {

    const row = button.closest("tr");
    const cells = row.querySelectorAll("td");

    for (let i = 1; i <= 5; i++) {

        const input = document.createElement("input");

        input.type = "text";
        input.value = cells[i].textContent;

        cells[i].innerHTML = "";
        cells[i].appendChild(input);
    }

    button.textContent = "Save";

    button.onclick = function () {
        saveLead(row, id);
    };
}


// Save Updated Lead
async function saveLead(row, id) {

    const inputs = row.querySelectorAll("input");

    const data = {
        full_name: inputs[0].value,
        email: inputs[1].value,
        phone: inputs[2].value,
        company_name: inputs[3].value,
        requirement: inputs[4].value
    };

    try {
        const response = await fetch(`${API_URL}/leads/update/${id}`, {
            method: "PUT",
            headers: getHeaders(),
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Update failed");
            return;
        }

        alert(result.message || "Lead updated successfully");

        getAllLeads();

    } catch (error) {
        alert("Server connection failed");
    }
}


// 7. Delete Lead
async function deleteLead(id) {

    if (!confirm("Are you sure you want to delete this lead?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/leads/delete/${id}`, {
            method: "DELETE",
            headers: getHeaders()
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Delete failed");
            return;
        }

        alert(result.message || "Lead deleted successfully");

        getAllLeads();

    } catch (error) {
        alert("Server connection failed");
    }
}


// 8. AI Chatbot
const chatMessages = document.getElementById("chat-messages");
const chatInput = document.getElementById("chat-input");
const sendButton = document.getElementById("send-message");
const clearButton = document.getElementById("clear-chat");

// Send Message
sendButton.addEventListener("click", sendMessage);

// Enter Key
chatInput.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});

async function sendMessage() {

    const question = chatInput.value.trim();

    if (!question || sendButton.disabled) return;

    // User Question
    const userMessage = document.createElement("p");
    userMessage.textContent = `You: ${question}`;
    chatMessages.appendChild(userMessage);

    chatInput.value = "";

    // Disable Send Button
    sendButton.disabled = true;

    // Show Loading
    const loadingMessage = document.createElement("p");
    loadingMessage.textContent = "AI is typing...";
    chatMessages.appendChild(loadingMessage);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    try {
        const response = await fetch(`${API_URL}/chatbot/ask`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const result = await response.json();

        // Remove Loading
        loadingMessage.remove();

        // Show AI Answer
        const botMessage = document.createElement("p");

        botMessage.textContent = response.ok
            ? `AI: ${result.answer}`
            : `AI: ${result.detail || "Something went wrong"}`;

        chatMessages.appendChild(botMessage);

    } catch (error) {

        loadingMessage.textContent = "AI: Server connection failed";

    } finally {

        sendButton.disabled = false;
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
}


// 9. Clear Chat
clearButton.addEventListener("click", function () {

    chatMessages.innerHTML = "<p>Welcome! How can I help you?</p>";

    chatInput.value = "";
});
