// ===== MOTYW =====
const savedTheme = localStorage.getItem("theme") || "dark";
document.documentElement.setAttribute("data-theme", savedTheme);

function toggleTheme() {
    const current = document.documentElement.getAttribute("data-theme");
    const next = current === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem("theme", next);
}

// ===== API HELPER =====
const API = {
    base: "/api",

    async get(path) {
        const res = await fetch(this.base + path);
        return res.json();
    },

    async post(path, body) {
        const res = await fetch(this.base + path, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body),
        });
        return res.json();
    },

    async delete(path) {
        const res = await fetch(this.base + path, { method: "DELETE" });
        return res.json();
    },
};

// ===== USERS =====
async function loadUsers() {
    const container = document.getElementById("users-list");
    if (!container) return;

    container.innerHTML = "<p>Ładowanie...</p>";

    const data = await API.get("/users");

    if (!data.success || data.data.length === 0) {
        container.innerHTML = "<p style='color:var(--text-muted)'>Brak użytkowników.</p>";
        return;
    }

    container.innerHTML = data.data
        .map(
            (u) => `
        <div class="user-item" id="user-${u.id}">
            <div>
                <strong>${u.username}</strong>
                <span> — ${u.email}</span>
            </div>
            <button class="btn btn-danger" onclick="deleteUser(${u.id})">Usuń</button>
        </div>`
        )
        .join("");
}

async function createUser(e) {
    e.preventDefault();
    const username = document.getElementById("username").value.trim();
    const email = document.getElementById("email").value.trim();

    const data = await API.post("/users", { username, email });

    showToast(data.message, data.success ? "success" : "error");

    if (data.success) {
        e.target.reset();
        loadUsers();
    }
}

async function deleteUser(id) {
    if (!confirm("Na pewno usunąć?")) return;
    const data = await API.delete(`/users/${id}`);
    showToast(data.message, data.success ? "success" : "error");
    if (data.success) {
        document.getElementById(`user-${id}`)?.remove();
    }
}

// ===== TOAST =====
function showToast(message, type = "success") {
    const toast = document.createElement("div");
    toast.className = `alert alert-${type}`;
    toast.style.cssText =
        "position:fixed;top:70px;right:20px;z-index:999;min-width:250px;animation:fadeIn .3s";
    toast.textContent = message;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 3000);
}
