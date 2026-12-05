
// =====================================
// TEACHMATE AI - MAIN JAVASCRIPT
// =====================================

// Backend connection settings.
// Add your actual backend URL when integrating.
const API_BASE_URL = "https://teachmate-ai-backend-f2u4.onrender.com/api";

// Connect the chatbot only for now.
// Other tools will remain in demo mode until their APIs are ready.
const USE_BACKEND = true;
const USE_CHAT_BACKEND = true;

let currentLanguage = localStorage.getItem("teachmateLanguage") || "en";
let teacher = localStorage.getItem("teachmateTeacher") || "Teacher";

const translations = window.translations;

function t(key) {
  return translations[currentLanguage]?.[key] ||
         translations.en[key] ||
         key;
}

// =====================================
// LANGUAGE SYSTEM
// =====================================

function applyLanguage(language) {
  if (!translations[language]) return;

  currentLanguage = language;

  localStorage.setItem("teachmateLanguage", language);
  document.documentElement.lang = language;

  // Translate text
  document.querySelectorAll("[data-i18n]").forEach(element => {
    const key = element.dataset.i18n;
    if (translations[language][key] !== undefined) {
      element.textContent = translations[language][key];
    }
  });

  // Translate placeholders
  document.querySelectorAll("[data-i18n-placeholder]").forEach(element => {
    const key = element.dataset.i18nPlaceholder;
    if (translations[language][key] !== undefined) {
      element.placeholder = translations[language][key];
    }
  });

  // Synchronize all language dropdowns
  document.querySelectorAll("[data-language-select]").forEach(select => {
    select.value = language;
  });

  // Synchronize content language dropdowns
  document.querySelectorAll(".content-language").forEach(select => {
    select.value = language;
  });

  // Update existing dynamic messages
  const chatWelcome = document.querySelector("#chatMessages .bot-message");
  if (chatWelcome && document.querySelectorAll("#chatMessages .message-bubble").length === 1) {
    chatWelcome.textContent = t("chatWelcome");
  }
}

// Change language
document.addEventListener("change", event => {
  if (event.target.matches("[data-language-select]")) {
    applyLanguage(event.target.value);

    const message = document.getElementById("languageMessage");
    if (message) message.textContent = t("languageChanged");
  }
});

// =====================================
// LOGIN
// =====================================

const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", event => {
  event.preventDefault();

  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;
  const message = document.getElementById("loginMessage");

  if (!email || !password) {
    message.textContent = t("fillLogin");
    return;
  }

  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    message.textContent = t("emailError");
    return;
  }

  // Demo login only: replace with real authentication API.
  teacher = email.split("@")[0];
  teacher = teacher.charAt(0).toUpperCase() + teacher.slice(1);

  localStorage.setItem("teachmateTeacher", teacher);
  showApplication();
});
// Demo frontend login shortcut
const demoLogin = document.querySelector(".demo-note");

demoLogin.addEventListener("click", () => {
    document.getElementById("email").value = "teacher@teachmate.ai";
    document.getElementById("password").value = "demo123";
    loginForm.requestSubmit();
});

demoLogin.style.cursor = "pointer";
function showApplication() {
  document.getElementById("loginPage").classList.add("hidden");
  document.getElementById("appPage").classList.remove("hidden");

  updateTeacherDetails();
  navigateTo("dashboard");
}

function updateTeacherDetails() {
  document.getElementById("welcomeUser").textContent = teacher;
  document.getElementById("sidebarUser").textContent = teacher;
  document.getElementById("sidebarAvatar").textContent = teacher.charAt(0).toUpperCase();
  document.getElementById("topAvatar").textContent = teacher.charAt(0).toUpperCase();
  document.getElementById("teacherName").value = teacher;
}

// Restore demo session
if (localStorage.getItem("teachmateTeacher")) {
  showApplication();
}

// Logout
document.getElementById("logoutBtn").addEventListener("click", () => {
  localStorage.removeItem("teachmateTeacher");
  document.getElementById("appPage").classList.add("hidden");
  document.getElementById("loginPage").classList.remove("hidden");
  document.getElementById("loginForm").reset();
});

// =====================================
// NAVIGATION
// =====================================

function navigateTo(sectionId) {
  const target = document.getElementById(sectionId);

  if (!target || !target.classList.contains("page-section")) {
    sectionId = "dashboard";
  }

  document.querySelectorAll(".page-section").forEach(section => {
    section.classList.add("hidden");
  });

  document.getElementById(sectionId).classList.remove("hidden");

  document.querySelectorAll(".nav-link").forEach(link => {
    link.classList.toggle(
      "active",
      link.dataset.section === sectionId
    );
  });

  history.replaceState(null, "", "#" + sectionId);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

document.querySelectorAll("[data-section]").forEach(link => {
  link.addEventListener("click", event => {
    event.preventDefault();
    navigateTo(link.dataset.section);
  });
});

// Quick tool links
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener("click", event => {
    const id = link.getAttribute("href").slice(1);
    const target = document.getElementById(id);

    if (target && target.classList.contains("page-section")) {
      event.preventDefault();
      navigateTo(id);
    }
  });
});

// =====================================
// PROFILE SETTINGS
// =====================================

document.getElementById("saveProfile").addEventListener("click", () => {
  const name = document.getElementById("teacherName").value.trim();

  if (!name) return;

  teacher = name;
  localStorage.setItem("teachmateTeacher", teacher);

  updateTeacherDetails();
  alert(t("profileSaved"));
});

// =====================================
// RECENT WORK AND STATISTICS
// =====================================

let recentWorks = JSON.parse(
  localStorage.getItem("teachmateRecent") || "[]"
);

function updateRecentWork(type, topic) {
  const item = {
    type,
    topic,
    date: new Date().toLocaleDateString()
  };

  recentWorks.unshift(item);
  recentWorks = recentWorks.slice(0, 10);

  localStorage.setItem("teachmateRecent", JSON.stringify(recentWorks));

  renderRecentWork();
  updateStatistics();
}

function renderRecentWork() {
  const container = document.getElementById("recentList");
  container.innerHTML = "";

  if (!recentWorks.length) {
    container.textContent = t("noRecent");
    return;
  }

  recentWorks.forEach(item => {
    const row = document.createElement("div");
    row.className = "recent-item";

    const title = document.createElement("strong");
    title.textContent = item.type + ": " + item.topic;

    const date = document.createElement("small");
    date.textContent = item.date;

    row.append(title, date);
    container.appendChild(row);
  });
}

function updateStatistics() {
  const count = type =>
    recentWorks.filter(item => item.type === type).length;

  document.getElementById("lessonCount").textContent = count("Lesson");
  document.getElementById("presentationCount").textContent = count("Presentation");
  document.getElementById("activityCount").textContent = count("Activity");
  document.getElementById("assessmentCount").textContent = count("Assessment");
}

// =====================================
// API HELPER
// =====================================

async function callBackend(endpoint, payload) {
  const response = await fetch(API_BASE_URL + endpoint, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      ...payload,
      language: payload.contentLanguage || currentLanguage
    })
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.error || "API request failed: " + response.status);
  }

  return result;
}

function showResult(elementId, heading, content, downloadUrl = null) {
  const container = document.getElementById(elementId);
  container.innerHTML = "";

  const title = document.createElement("h3");
  title.textContent = heading;

  const text = document.createElement("pre");
  text.textContent = typeof content === "string"
    ? content
    : JSON.stringify(content, null, 2);

  container.append(title, text);

  if (downloadUrl) {
    const link = document.createElement("a");
    link.href = downloadUrl.startsWith("http")
    ? downloadUrl
    : API_BASE_URL + downloadUrl.replace(/^\/api/, "");
    link.textContent = t("download");
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.download = "";
    container.appendChild(link);
  }

  container.classList.remove("hidden");
  container.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

// =====================================
// GENERATE CONTENT
// =====================================

async function handleGeneration({
  formId,
  endpoint,
  resultId,
  title,
  type
}) {
  const form = document.getElementById(formId);

  form.addEventListener("submit", async event => {
    event.preventDefault();

    const button = form.querySelector('button[type="submit"]');
    const originalText = button.textContent;

    button.disabled = true;
    button.textContent = t("generating");

    const formData = Object.fromEntries(new FormData(form).entries());

    try {
      let result


if (
    endpoint === "/generate-lesson" ||
    endpoint === "/generate-ppt" ||
    endpoint === "/generate-activity" ||
    endpoint === "/generate-assessment"
) {
    result = await callBackend(endpoint, formData);
} else {
    result = t("demoReply");
}

      const content = result.content ||
        result.response ||
        result.message ||
        result;

      showResult(
        resultId,
        title,
        content,
        result.download_url || result.ppt_url || null
      );

      updateRecentWork(type, formData.topic || "Untitled");

    } catch (error) {
      console.error(error);
      showResult(resultId, t("error"), t("chatError"));
    } finally {
      button.disabled = false;
      button.textContent = originalText;
    }
  });
}

handleGeneration({
  formId: "lessonForm",
  endpoint: "/generate-lesson",
  resultId: "lessonResult",
  title: "Lesson Plan",
  type: "Lesson"
});

handleGeneration({
  formId: "pptForm",
  endpoint: "/generate-ppt",
  resultId: "pptResult",
  title: "Presentation",
  type: "Presentation"
});

handleGeneration({
  formId: "activityForm",
  endpoint: "/generate-activity",
  resultId: "activityResult",
  title: "Learning Activity",
  type: "Activity"
});

handleGeneration({
  formId: "assessmentForm",
  endpoint: "/generate-assessment",
  resultId: "assessmentResult",
  title: "Assessment",
  type: "Assessment"
});

// =====================================
// CHATBOT
// =====================================

const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatMessages = document.getElementById("chatMessages");

function addChatMessage(message, sender) {
  const bubble = document.createElement("div");
  bubble.className = "message-bubble " +
    (sender === "user" ? "user-message" : "bot-message");

  bubble.textContent = message;
  chatMessages.appendChild(bubble);
  chatMessages.scrollTop = chatMessages.scrollHeight;

  return bubble;
}

chatForm.addEventListener("submit", async event => {
  event.preventDefault();

  const question = chatInput.value.trim();
  if (!question) return;

  addChatMessage(question, "user");
  chatInput.value = "";

  const loading = addChatMessage(t("generating"), "bot");

  try {
    let answer;

    if (USE_CHAT_BACKEND) {
  const result = await callBackend("/chat", {
    prompt: question
  });

  answer = result.answer;
} else {
  answer = t("demoReply");
}

    loading.textContent = answer;

  } catch (error) {
    console.error(error);
    loading.textContent = t("chatError");
  }
});

// =====================================
// PDF UPLOAD
// =====================================

const pdfFile = document.getElementById("pdfFile");

pdfFile.addEventListener("change", () => {
  const file = pdfFile.files[0];
  const display = document.getElementById("fileName");

  if (!file) {
    display.textContent = "";
    return;
  }

  if (file.type !== "application/pdf" &&
      !file.name.toLowerCase().endsWith(".pdf")) {
    display.textContent = t("pdfOnly");
    pdfFile.value = "";
    return;
  }

  if (file.size > 10 * 1024 * 1024) {
    display.textContent = t("pdfTooLarge");
    pdfFile.value = "";
    return;
  }

  display.textContent = t("selectedFile") + " " + file.name;
});

document.getElementById("pdfForm").addEventListener("submit", async event => {
  event.preventDefault();

  const file = pdfFile.files[0];

  if (!file) {
    showResult("pdfResult", t("error"), t("noFile"));
    return;
  }

  if (file.type !== "application/pdf" &&
      !file.name.toLowerCase().endsWith(".pdf")) {
    showResult("pdfResult", t("error"), t("pdfOnly"));
    return;
  }

  if (file.size > 10 * 1024 * 1024) {
    showResult("pdfResult", t("error"), t("pdfTooLarge"));
    return;
  }

  const form = event.currentTarget;
  const button = form.querySelector('button[type="submit"]');
  const originalText = button.textContent;

  button.disabled = true;
  button.textContent = t("generating");

  try {
    let result;

    if (USE_BACKEND) {
      const data = new FormData();
      data.append("file", file);
      data.append("slides", form.elements.slides.value);
      data.append("language", currentLanguage);

      const response = await fetch(API_BASE_URL + "/upload", {
        method: "POST",
        body: data
      });

      if (!response.ok) throw new Error("PDF upload failed");

      result = await response.json();
    } else {
      result = { message: t("demoReply") };
    }

    showResult(
      "pdfResult",
      t("pdfResources"),
      result.message || result.response || result,
      result.download_url || result.ppt_url || null
    );

    updateRecentWork("Presentation", file.name);

  } catch (error) {
    console.error(error);
    showResult("pdfResult", t("error"), t("chatError"));
  } finally {
    button.disabled = false;
    button.textContent = originalText;
  }
});

// =====================================
// INITIALIZATION
// =====================================

document.addEventListener("DOMContentLoaded", () => {
  applyLanguage(currentLanguage);
  renderRecentWork();
  updateStatistics();

  document.querySelectorAll(".content-language").forEach(select => {
    select.value = currentLanguage;
  });

  const section = location.hash.replace("#", "");

  if (document.getElementById(section)?.classList.contains("page-section")) {
    navigateTo(section);
  }
});
