const themes = [
  {
    name: "Aurora",
    accent: "#7f8cff",
    accent2: "#3ad1ff",
    baseHue: 220,
  },
  {
    name: "Solstice",
    accent: "#f68b5f",
    accent2: "#ffc26f",
    baseHue: 24,
  },
  {
    name: "Verdant",
    accent: "#38d39f",
    accent2: "#79f1c6",
    baseHue: 145,
  },
  {
    name: "Nocturne",
    accent: "#6b5cff",
    accent2: "#c07cff",
    baseHue: 260,
  },
  {
    name: "Sterling",
    accent: "#3f73ff",
    accent2: "#6fe0ff",
    baseHue: 200,
  },
];

const themeSelect = document.getElementById("themeSelect");
const clock = document.getElementById("clock");
const loginForm = document.getElementById("loginForm");
const loginStatus = document.getElementById("loginStatus");
const emailInput = document.getElementById("emailInput");
const passwordInput = document.getElementById("passwordInput");
const moduleCount = document.getElementById("moduleCount");
const groupCount = document.getElementById("groupCount");
const featureCount = document.getElementById("featureCount");
const adminModuleCount = document.getElementById("adminModuleCount");
const boardRequestCount = document.getElementById("boardRequestCount");
const communityGroupCount = document.getElementById("communityGroupCount");
const workspaceTabs = document.getElementById("workspaceTabs");

const API_BASE = "http://localhost:8000/api/v1";

let verifyTimer;

function setTheme(theme) {
  document.documentElement.style.setProperty("--theme-accent", theme.accent);
  document.documentElement.style.setProperty("--theme-accent-2", theme.accent2);
  applyTimeTint(theme.baseHue);
}

function applyTimeTint(baseHue) {
  const now = new Date();
  const minutes = now.getHours() * 60 + now.getMinutes();
  const dawn = 6 * 60;
  const dusk = 20 * 60;
  const clamped = Math.min(Math.max(minutes, dawn), dusk);
  const progress = (clamped - dawn) / (dusk - dawn || 1);
  const lightness = 96 - progress * 30;
  const surface = 100 - progress * 18;

  document.documentElement.style.setProperty(
    "--theme-bg",
    `hsl(${baseHue}, 40%, ${lightness}%)`
  );
  document.documentElement.style.setProperty(
    "--theme-surface",
    `hsl(${baseHue}, 32%, ${surface}%)`
  );
  document.documentElement.style.setProperty(
    "--theme-text",
    `hsl(${baseHue}, 24%, ${18 - progress * 6}%)`
  );
  document.documentElement.style.setProperty(
    "--theme-muted",
    `hsl(${baseHue}, 16%, ${42 - progress * 8}%)`
  );
  document.documentElement.style.setProperty(
    "--theme-border",
    `hsla(${baseHue}, 18%, ${60 - progress * 18}%, 0.3)`
  );
  document.documentElement.style.setProperty(
    "--theme-glow",
    `hsla(${baseHue}, 70%, ${70 - progress * 20}%, 0.35)`
  );
}

function updateClock() {
  const now = new Date();
  clock.textContent = now.toLocaleString();
}

function renderThemes() {
  themeSelect.innerHTML = "";
  themes.forEach((theme, index) => {
    const option = document.createElement("option");
    option.value = index;
    option.textContent = theme.name;
    themeSelect.appendChild(option);
  });
  themeSelect.value = "0";
  setTheme(themes[0]);
}

async function refreshMetrics() {
  try {
    const [modules, groups, featureRequests] = await Promise.all([
      fetch(`${API_BASE}/modules/`).then((res) => res.json()),
      fetch(`${API_BASE}/groups/`).then((res) => res.json()),
      fetch(`${API_BASE}/feature-requests/`).then((res) => res.json()),
    ]);
    moduleCount.textContent = Array.isArray(modules) ? modules.length : "--";
    groupCount.textContent = Array.isArray(groups) ? groups.length : "--";
    featureCount.textContent = Array.isArray(featureRequests)
      ? featureRequests.length
      : "--";
    if (adminModuleCount) {
      adminModuleCount.textContent = moduleCount.textContent;
    }
    if (boardRequestCount) {
      boardRequestCount.textContent = featureCount.textContent;
    }
    if (communityGroupCount) {
      communityGroupCount.textContent = groupCount.textContent;
    }
  } catch (error) {
    moduleCount.textContent = "--";
    groupCount.textContent = "--";
    featureCount.textContent = "--";
    if (adminModuleCount) {
      adminModuleCount.textContent = "--";
    }
    if (boardRequestCount) {
      boardRequestCount.textContent = "--";
    }
    if (communityGroupCount) {
      communityGroupCount.textContent = "--";
    }
  }
}

async function verifyCredentials() {
  clearTimeout(verifyTimer);
  verifyTimer = setTimeout(async () => {
    const email = emailInput.value.trim();
    const password = passwordInput.value.trim();
    if (!email || !password) {
      loginStatus.textContent = "";
      loginStatus.className = "status";
      return;
    }
    const payload = new URLSearchParams();
    payload.append("username", email);
    payload.append("password", password);
    try {
      const response = await fetch(`${API_BASE}/auth/verify`, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: payload,
      });
      const data = await response.json();
      if (data.valid) {
        loginStatus.textContent = "Credentials verified.";
        loginStatus.className = "status status--ok";
      } else {
        loginStatus.textContent = "Credentials not recognized.";
        loginStatus.className = "status status--bad";
      }
    } catch (error) {
      loginStatus.textContent = "Verification unavailable.";
      loginStatus.className = "status status--bad";
    }
  }, 600);
}

loginForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = new URLSearchParams();
  payload.append("username", emailInput.value.trim());
  payload.append("password", passwordInput.value.trim());
  try {
    const response = await fetch(`${API_BASE}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: payload,
    });
    if (!response.ok) {
      loginStatus.textContent = "Login failed. Check your credentials.";
      loginStatus.className = "status status--bad";
      return;
    }
    loginStatus.textContent = "Login success. Token stored locally.";
    loginStatus.className = "status status--ok";
    const data = await response.json();
    localStorage.setItem("eoex_token", data.access_token);
  } catch (error) {
    loginStatus.textContent = "Login unavailable.";
    loginStatus.className = "status status--bad";
  }
});

emailInput.addEventListener("input", verifyCredentials);
passwordInput.addEventListener("input", verifyCredentials);

renderThemes();
updateClock();
refreshMetrics();

setInterval(() => {
  updateClock();
  const currentTheme = themes[Number(themeSelect.value) || 0];
  applyTimeTint(currentTheme.baseHue);
}, 60000);

themeSelect.addEventListener("change", (event) => {
  const theme = themes[Number(event.target.value) || 0];
  setTheme(theme);
});

if (workspaceTabs) {
  workspaceTabs.addEventListener("click", (event) => {
    const target = event.target;
    if (!target.classList.contains("tab")) return;
    const tab = target.getAttribute("data-tab");
    document.querySelectorAll(".tab").forEach((button) => {
      button.classList.toggle("active", button.getAttribute("data-tab") === tab);
    });
    document.querySelectorAll(".workspace__panel").forEach((panel) => {
      panel.classList.toggle("active", panel.getAttribute("data-panel") === tab);
    });
  });
}
