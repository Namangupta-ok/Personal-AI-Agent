
const $ = (id) => document.getElementById(id);

const escapeHtml = (value) =>
    String(value ?? "").replace(/[&<>"']/g, (char) => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;",
    })[char]);

const formatDate = (value) => {
    if (!value) return "No deadline set";

    const date = new Date(`${value}T12:00:00`);
    if (Number.isNaN(date.getTime())) return String(value);

    return date.toLocaleDateString(undefined, {
        month: "short",
        day: "numeric",
        year: "numeric",
    });
};

const normalize = (value) => String(value ?? "").toLowerCase();

async function apiGet(path) {
    const response = await fetch(path);
    if (!response.ok) {
        throw new Error(`Request failed (${response.status})`);
    }
    return response.json();
}

async function apiRequest(path, method, data = null) {
    const options = {
        method,
        headers: { "Content-Type": "application/json" },
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(path, options);

    if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        throw new Error(error.detail || `Request failed (${response.status})`);
    }

    return response.json().catch(() => ({}));
}

function statusBadge(status) {
    const value = String(status || "Unknown");
    const normalized = normalize(value);
    let style = "";

    if (["completed", "complete", "accepted", "hired"].includes(normalized)) {
        style = "complete";
    } else if (["interview", "under review", "in progress"].includes(normalized)) {
        style = "review";
    }

    return `<span class="status-badge ${style}">${escapeHtml(value)}</span>`;
}

function renderTasks(tasks) {
    const pending = tasks.filter(
        (task) => normalize(task.status) === "pending"
    );

    $("priority-list").innerHTML = pending.length
        ? pending.slice(0, 4).map((task, index) => `
            <div class="priority-item">
                <span class="priority-number">${index + 1}</span>
                <div>
                    <strong>${escapeHtml(task.title)}</strong>
                    <small>Due: ${escapeHtml(formatDate(task.due_date))}</small>
                </div>
            </div>
        `).join("")
        : '<p class="muted">No pending tasks found in your database.</p>';

    $("academic-list").innerHTML = tasks.length
        ? tasks.map((task) => `
            <div class="record-item">
                <div class="record-main">
                    <strong>${escapeHtml(task.title)}</strong>
                    <small>${escapeHtml(task.category || "Uncategorized")} · ${escapeHtml(formatDate(task.due_date))}</small>
                </div>
                <div class="record-meta">${statusBadge(task.status)}</div>
            </div>
        `).join("")
        : '<p class="muted">No academic tasks saved yet.</p>';
}

function renderApplications(applications) {
    $("application-list").innerHTML = applications.length
        ? applications.map((application) => `
            <div class="record-item">
                <div class="record-main">
                    <strong>${escapeHtml(application.company_name)}</strong>
                    <small>${escapeHtml(application.role || "Role not specified")}</small>
                    ${application.applied_date
                        ? `<small>Applied: ${escapeHtml(formatDate(application.applied_date))}</small>`
                        : ""}
                </div>

                <div class="record-meta">
                    ${statusBadge(application.status)}
                    <div class="application-actions">
                        <button type="button"
                            class="edit-application"
                            data-id="${application.id}">
                            Edit
                        </button>
                        <button type="button"
                            class="delete-application"
                            data-id="${application.id}">
                            Delete
                        </button>
                    </div>
                </div>
            </div>
        `).join("")
        : '<p class="muted">No applications saved yet.</p>';
}

// SKILLS DISPLAY

function renderSkills(skills) {
    $("skills-list").innerHTML = skills.length
        ? skills.map((skill) => {
            const proficiency = String(skill.proficiency_level || "Not set");
            const level = normalize(proficiency);

            const knownLevels = {
                beginner: 25,
                basic: 25,
                intermediate: 55,
                proficient: 75,
                advanced: 85,
                expert: 100,
            };

            const progress = knownLevels[level] ?? 0;

            return `
                <div class="skill-item">
                    <div class="skill-top">
                        <strong>${escapeHtml(skill.skill_name)}</strong>
                        <span>${escapeHtml(proficiency)}</span>
                    </div>

                    <small>${escapeHtml(skill.target_role || "No target role specified")}</small>

                    <div class="skill-bar" role="progressbar"
                         aria-label="${escapeHtml(skill.skill_name)} proficiency estimate"
                         aria-valuemin="0" aria-valuemax="100"
                         aria-valuenow="${progress}">
                        <span style="width:${progress}%"></span>
                    </div>

                    <div class="application-actions">
                        <button type="button"
                            class="edit-skill"
                            data-id="${skill.id}">
                            Edit
                        </button>

                        <button type="button"
                            class="delete-skill"
                            data-id="${skill.id}">
                            Delete
                        </button>
                    </div>
                </div>
            `;
        }).join("")
        : '<p class="muted">No skills saved yet.</p>';
}

// DASHBOARD LOADING

async function loadDashboard() {
    $("today-date").textContent = new Date().toLocaleDateString(undefined, {
        weekday: "short",
        month: "short",
        day: "numeric",
        year: "numeric",
    });

    try {
        const [dashboard, summary] = await Promise.all([
            apiGet("/dashboard"),
            apiGet("/dashboard/summary"),
        ]);

        const tasks = dashboard.academic_tasks || [];
        const pendingTasks = dashboard.pending_tasks || [];
        const applications = dashboard.job_applications || [];
        const skills = dashboard.skills || [];

        $("total-tasks").textContent = summary.total_tasks ?? tasks.length;
        $("pending-tasks").textContent = summary.pending_tasks ?? pendingTasks.length;
        $("total-applications").textContent =
            summary.total_applications ?? applications.length;
        $("total-skills").textContent = summary.total_skills ?? skills.length;

        renderTasks(tasks);
        renderApplications(applications);
        renderSkills(skills);

        $("connection-status").textContent = "API connected";
        $("api-health").textContent = "Connected";
        $("api-health").className = "state-ok";
        $("data-health").textContent = "Loaded";
        $("data-health").className = "state-ok";

    } catch (error) {
        $("connection-status").textContent = "Connection failed";
        $("api-health").textContent = "Unavailable";
        $("api-health").className = "state-error";
        $("data-health").textContent = "Unavailable";
        $("data-health").className = "state-error";

        $("priority-list").innerHTML =
            '<p class="muted">Could not load tasks. Check that the API server is running.</p>';
        $("academic-list").innerHTML =
            '<p class="muted">Could not load academic tasks.</p>';
        $("application-list").innerHTML =
            '<p class="muted">Could not load applications.</p>';
        $("skills-list").innerHTML =
            '<p class="muted">Could not load skills.</p>';

        console.error("Dashboard loading failed:", error);
    }
}

// APPLICATION MANAGEMENT

function openApplicationForm(application = null) {
    const form = $("application-form");

    form.hidden = false;

    $("application-form-title").textContent =
        application ? "Edit Application" : "Add Application";

    $("application-id").value = application?.id ?? "";
    $("company-name").value = application?.company_name ?? "";
    $("application-role").value = application?.role ?? "";
    $("application-date").value = application?.applied_date ?? "";
    $("application-status").value = application?.status ?? "Applied";
    $("application-notes").value = application?.notes ?? "";
    $("application-message").textContent = "";

    form.scrollIntoView({ behavior: "smooth", block: "center" });
    $("company-name").focus();
}

function closeApplicationForm() {
    $("application-form").hidden = true;
    $("application-form").reset();
    $("application-id").value = "";
    $("application-message").textContent = "";
}

$("add-application").addEventListener("click", () => {
    openApplicationForm();
});

$("cancel-application").addEventListener("click", closeApplicationForm);

$("application-form").addEventListener("submit", async (event) => {
    event.preventDefault();

    const id = $("application-id").value;

    const data = {
        company_name: $("company-name").value.trim(),
        role: $("application-role").value.trim(),
        status: $("application-status").value,
        applied_date: $("application-date").value || null,
        notes: $("application-notes").value.trim() || null,
    };

    const saveButton = $("application-form").querySelector(
        'button[type="submit"]'
    );

    saveButton.disabled = true;
    $("application-message").textContent = "Saving...";

    try {
        if (id) {
            await apiRequest(`/applications/${id}`, "PUT", data);
        } else {
            await apiRequest("/applications", "POST", data);
        }

        closeApplicationForm();
        await loadDashboard();

    } catch (error) {
        $("application-message").textContent = error.message;
    } finally {
        saveButton.disabled = false;
    }
});

$("application-list").addEventListener("click", async (event) => {
    const editButton = event.target.closest(".edit-application");
    const deleteButton = event.target.closest(".delete-application");

    if (editButton) {
        try {
            const applications = await apiGet("/applications");

            const application = applications.find(
                (item) => String(item.id) === editButton.dataset.id
            );

            if (application) {
                openApplicationForm(application);
            }
        } catch (error) {
            alert(`Could not load application: ${error.message}`);
        }
    }

    if (deleteButton) {
        const id = deleteButton.dataset.id;

        if (!confirm("Are you sure you want to delete this application?")) {
            return;
        }

        deleteButton.disabled = true;

        try {
            await apiRequest(`/applications/${id}`, "DELETE");
            await loadDashboard();

        } catch (error) {
            alert(`Could not delete application: ${error.message}`);
            deleteButton.disabled = false;
        }
    }
});

// SKILLS MANAGEMENT

function openSkillForm(skill = null) {
    $("skill-form").hidden = false;

    $("skill-form-title").textContent =
        skill ? "Edit Skill" : "Add Skill";

    $("skill-id").value = skill?.id ?? "";
    $("skill-name").value = skill?.skill_name ?? "";
    $("skill-level").value = skill?.proficiency_level ?? "";
    $("skill-target-role").value = skill?.target_role ?? "";
    $("skill-message").textContent = "";

    $("skill-form").scrollIntoView({
        behavior: "smooth",
        block: "center",
    });

    $("skill-name").focus();
}

function closeSkillForm() {
    $("skill-form").hidden = true;
    $("skill-form").reset();
    $("skill-id").value = "";
    $("skill-message").textContent = "";
}

$("add-skill").addEventListener("click", () => {
    openSkillForm();
});

$("cancel-skill").addEventListener("click", closeSkillForm);

$("skill-form").addEventListener("submit", async (event) => {
    event.preventDefault();

    const id = $("skill-id").value;

    const data = {
        skill_name: $("skill-name").value.trim(),
        proficiency_level: $("skill-level").value || null,
        target_role: $("skill-target-role").value.trim() || null,
    };

    const saveButton = $("skill-form").querySelector(
        'button[type="submit"]'
    );

    saveButton.disabled = true;
    $("skill-message").textContent = "Saving skill...";

    try {
        if (id) {
            await apiRequest(`/skills/${id}`, "PUT", data);
        } else {
            await apiRequest("/skills", "POST", data);
        }

        closeSkillForm();
        await loadDashboard();

    } catch (error) {
        $("skill-message").textContent = error.message;
    } finally {
        saveButton.disabled = false;
    }
});

$("skills-list").addEventListener("click", async (event) => {
    const editButton = event.target.closest(".edit-skill");
    const deleteButton = event.target.closest(".delete-skill");

    if (editButton) {
        try {
            const skills = await apiGet("/skills");

            const skill = skills.find(
                (item) => String(item.id) === editButton.dataset.id
            );

            if (skill) {
                openSkillForm(skill);
            }

        } catch (error) {
            alert(`Could not load skill: ${error.message}`);
        }
    }

    if (deleteButton) {
        const id = deleteButton.dataset.id;

        if (!confirm("Are you sure you want to delete this skill?")) {
            return;
        }

        deleteButton.disabled = true;

        try {
            await apiRequest(`/skills/${id}`, "DELETE");
            await loadDashboard();

        } catch (error) {
            alert(`Could not delete skill: ${error.message}`);
            deleteButton.disabled = false;
        }
    }
});

// AI DAILY PLAN

function renderPlanText(text) {
    const root = $("plan-content");
    root.replaceChildren();

    const lines = String(text).split(/\r?\n/);
    let list = null;

    for (const rawLine of lines) {
        const line = rawLine.trim().replace(/^\\(?=[#*])/, "");

        if (!line || /^---+$/.test(line)) {
            list = null;
            continue;
        }

        const heading = line.match(/^(#{1,3})\s+(.+)$/);

        if (heading) {
            list = null;

            const element = document.createElement(
                `h${Math.min(heading[1].length + 1, 4)}`
            );

            element.textContent = heading[2].replace(/\*\*/g, "");
            root.appendChild(element);
            continue;
        }

        const bullet = line.match(/^[-*]\s+(.+)$/);
        const numbered = line.match(/^\d+[.)]\s+(.+)$/);

        if (bullet || numbered) {
            if (!list) {
                list = document.createElement(numbered ? "ol" : "ul");
                root.appendChild(list);
            }

            const item = document.createElement("li");
            item.textContent = (bullet || numbered)[1].replace(/\*\*/g, "");
            list.appendChild(item);
            continue;
        }

        list = null;

        const paragraph = document.createElement("p");
        paragraph.textContent = line.replace(/\*\*/g, "");
        root.appendChild(paragraph);
    }
}

async function generatePlan() {
    const button = $("generate-plan");
    const section = $("plan-section");

    button.disabled = true;
    button.innerHTML = "<span>◌</span> Planning in progress...";
    section.hidden = false;

    $("plan-status").textContent =
        "Gemini is reviewing your saved records. This may take a little while.";

    $("plan-content").replaceChildren();
    section.scrollIntoView({ behavior: "smooth", block: "start" });

    try {
        const result = await apiGet("/agent/daily-plan");

        if (result.status !== "success" || !result.plan) {
            throw new Error("The API did not return a daily plan.");
        }

        renderPlanText(result.plan);

        $("plan-status").textContent =
            "Plan generated from your current saved records.";

        $("ai-health").textContent = "Plan generated";
        $("ai-health").className = "state-ok";

    } catch (error) {
        $("plan-status").textContent = "Could not generate the plan.";

        const message = document.createElement("p");

        message.textContent =
            `${error.message}. Check that the backend is running and try again.`;

        $("plan-content").replaceChildren(message);
        $("ai-health").textContent = "Request failed";
        $("ai-health").className = "state-error";

        console.error("Daily plan failed:", error);

    } finally {
        button.disabled = false;
        button.innerHTML = "<span>✦</span> Generate my daily plan";
    }
}

$("generate-plan").addEventListener("click", generatePlan);

$("close-plan").addEventListener("click", () => {
    $("plan-section").hidden = true;
});

// NAVIGATION

document.querySelectorAll(".nav-link").forEach((link) => {
    link.addEventListener("click", () => {
        document.querySelectorAll(".nav-link").forEach((item) => {
            item.classList.remove("active");
        });

        link.classList.add("active");
    });
});

// INITIAL LOAD

loadDashboard();
