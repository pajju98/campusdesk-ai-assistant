/**
 * script.js — Full Event Handling for CampusDesk AI / Student Query Chatbot
 * ==========================================================================
 * All interactive controls fully wired:
 *   1.  Dual-theme (White / Black) toggle with localStorage persistence.
 *   2.  Send button + Enter key — validation, disable-during-fetch, re-enable.
 *   3.  Input textarea locked during fetch to prevent duplicate submissions.
 *   4.  Send button icon morphs to a spinner while the bot is thinking.
 *   5.  Suggestion chips: locked during fetch, re-rendered from server data.suggestions.
 *   6.  Copy-to-clipboard on every bot card (navigator.clipboard + execCommand fallback).
 *   7.  Clear Chat: resets feed, restores default chips, refocuses input.
 *   8.  External bare URLs converted to action pill buttons in bot responses.
 *   9.  KEA/KCET code badges highlighted in monospace pills.
 *  10.  Responsive table wrapper + semantic bullet-list conversion.
 *  11.  Toast notification system for user feedback.
 *  12.  Auto-resizing textarea (Shift+Enter = newline, Enter = send).
 */

// ── 0. DOM ELEMENT REFERENCES ─────────────────────────────────────────────────
const chatMessages   = document.getElementById("chatMessages");
const chatWindow     = document.getElementById("chatWindow");
const userInput      = document.getElementById("userInput");
const sendButton     = document.getElementById("sendButton");
const themeToggleBtn = document.getElementById("themeToggle") || document.getElementById("themeToggleBtn");
const themeToggle    = themeToggleBtn;
const themeIcon      = document.getElementById("themeIcon");
const suggestionsArea = document.getElementById("suggestionsArea");   // the outer wrapper
const suggestionsList = document.getElementById("suggestions") ||      // inner scrollable strip
                        suggestionsArea?.querySelector(".suggestion-buttons");

// Track whether a fetch is in-flight so we can guard against duplicate sends
let _isFetching = false;

// Default chips shown on load / after clear
const DEFAULT_CHIPS = [
    { icon: "🏛️", label: "All 23 IITs",                text: "List all IITs" },
    { icon: "🏛️", label: "All 31 NITs",                text: "List of NITs in India" },
    { icon: "🎯", label: "KCET Code for RVCE",         text: "KCET code for RVCE" },
    { icon: "🎯", label: "KEA Code for MITE",          text: "KEA code for MITE" },
    { icon: "🌊", label: "Colleges in Mangaluru",      text: "Engineering colleges in Mangalore" },
    { icon: "🏙️", label: "Colleges in Bengaluru",      text: "Colleges in Bangalore under KCET" },
    { icon: "🏛️", label: "NITK Home State Quota",      text: "NIT Surathkal home state quota" },
    { icon: "⚖️", label: "Compare NITK vs RVCE",       text: "Compare NITK and RVCE" },
    { icon: "💰", label: "IIT Bombay Fees",            text: "What are the fees at IIT Bombay?" },
    { icon: "📚", label: "IIT Madras Courses",         text: "What BTech courses does IIT Madras offer?" },
    { icon: "📄", label: "Required Documents",         text: "What documents are required for admission?" },
    { icon: "❓", label: "Help & Capabilities",        text: "help" },
];

// ── 1. DUAL THEME MANAGEMENT ─────────────────────────────────────────────────
function applyTheme(theme) {
    const isLight = (theme === "light" || theme === "white");
    const activeTheme = isLight ? "light" : "dark";

    if (document.body) {
        document.body.classList.toggle("light-mode", isLight);
    }
    document.documentElement.setAttribute("data-theme", activeTheme);
    localStorage.setItem("chatbot_theme", activeTheme);
    localStorage.setItem("theme", isLight ? "white" : "black");

    const iconChar = isLight ? "☀️" : "🌙";
    const label = isLight ? "Switch to Dark Mode" : "Switch to Light Mode";

    const btn = document.getElementById("themeToggle") || document.getElementById("themeToggleBtn");
    const icon = document.getElementById("themeIcon");

    if (icon) {
        icon.textContent = iconChar;
    } else if (btn) {
        btn.textContent = iconChar;
    }

    if (btn) {
        btn.setAttribute("title", label);
        btn.setAttribute("aria-label", label);
    }
}

function initTheme() {
    const savedTheme = localStorage.getItem("chatbot_theme") || localStorage.getItem("theme") || "dark";
    applyTheme(savedTheme);
}

function toggleTheme() {
    const isLight = document.body
        ? document.body.classList.contains("light-mode")
        : (document.documentElement.getAttribute("data-theme") === "light");
    applyTheme(isLight ? "dark" : "light");
}

function setupThemeToggle() {
    const btn = document.getElementById("themeToggle") || document.getElementById("themeToggleBtn");
    if (btn && !btn._themeListenerAttached) {
        btn._themeListenerAttached = true;
        btn.addEventListener("click", () => {
            document.body.classList.toggle("light-mode");
            const isLight = document.body.classList.contains("light-mode");
            const iconChar = isLight ? "☀️" : "🌙";
            const icon = document.getElementById("themeIcon");
            if (icon) {
                icon.textContent = iconChar;
            } else {
                btn.textContent = iconChar;
            }
            localStorage.setItem("chatbot_theme", isLight ? "light" : "dark");
            applyTheme(isLight ? "light" : "dark");
        });
    }
}

setupThemeToggle();
document.addEventListener("DOMContentLoaded", () => {
    setupThemeToggle();
    initTheme();
});

// Run immediately so the correct theme is applied before first paint
initTheme();

// ── 2. UTILITY HELPERS ───────────────────────────────────────────────────────
function getCurrentTime() {
    const now  = new Date();
    let h      = now.getHours();
    const m    = now.getMinutes().toString().padStart(2, "0");
    const ampm = h >= 12 ? "PM" : "AM";
    h          = h % 12 || 12;
    return `${h}:${m} ${ampm}`;
}

function scrollToBottom() {
    const target = chatWindow || chatMessages;
    if (target) {
        target.scrollTo({ top: target.scrollHeight, behavior: "smooth" });
    }
}

/** Safe HTML entity escaping — prevents XSS from user-typed content */
function escapeHTML(text) {
    const div = document.createElement("div");
    div.appendChild(document.createTextNode(text));
    return div.innerHTML;
}

/** Brief toast notification at the bottom of the screen */
function showToast(message) {
    let toast = document.querySelector(".toast-notice");
    if (!toast) {
        toast = document.createElement("div");
        toast.className = "toast-notice";
        document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.add("show");
    clearTimeout(toast._hideTimer);
    toast._hideTimer = setTimeout(() => toast.classList.remove("show"), 2200);
}

// Set welcome card timestamp when page loads
window.addEventListener("load", () => {
    const welcomeTimeEl = document.getElementById("welcomeTime");
    if (welcomeTimeEl) welcomeTimeEl.textContent = getCurrentTime();
    if (userInput) userInput.focus();
});

// ── 3. RICH RESPONSE PARSER ──────────────────────────────────────────────────
/**
 * Processes the raw HTML string returned by chatbot.py into a richer,
 * more visually polished format:
 *  a) Wraps <table> in a scrollable .table-container
 *  b) Adds target="_blank" rel="noopener noreferrer" class="chat-link" to <a> tags
 *  c) Converts bare https:// URLs NOT already inside <a> tags into pill buttons
 *  d) Converts bullet-point lines (• / -) into semantic <ul><li> lists
 *  e) Highlights KEA/KCET codes like E005 in monospace .badge-code pills
 */
function renderBotResponse(html) {
    if (!html) return "";
    let out = html;

    // (a) Responsive table wrapper
    if (out.includes("<table") && !out.includes("table-container")) {
        out = out.replace(/(<table[\s\S]*?<\/table>)/gi,
            '<div class="table-container">$1</div>');
    }

    // (b) Enhance existing <a> tags
    out = out.replace(/<a\s+(?:[^>]*?\s+)?href=(["'])(.*?)\1([^>]*)>/gi,
        (match, q, href, rest) => {
            const hasTarget = /target=/i.test(match);
            const hasRel    = /rel=/i.test(match);
            const hasClass  = /class=/i.test(match);
            let attrs = `href="${href}"`;
            if (!hasTarget) attrs += ' target="_blank"';
            if (!hasRel)    attrs += ' rel="noopener noreferrer"';
            if (!hasClass)  attrs += ' class="chat-link"';
            else            attrs += rest.replace(/class=(["'])(.*?)\1/i, 'class="$2 chat-link"');
            return `<a ${attrs}>`;
        }
    );

    // (c) Convert bare https:// URLs (not inside an existing <a>) to pill link buttons
    // We temporarily replace existing <a>...</a> blocks, then convert bare URLs, then restore
    const anchorPlaceholders = [];
    out = out.replace(/<a[\s\S]*?<\/a>/gi, (match) => {
        const idx = anchorPlaceholders.length;
        anchorPlaceholders.push(match);
        return `%%ANCHOR_${idx}%%`;
    });

    out = out.replace(/\bhttps?:\/\/[^\s<"'`\)]+/gi, (url) => {
        // Shorten display text to hostname
        let displayUrl = url;
        try {
            displayUrl = new URL(url).hostname.replace(/^www\./, "");
        } catch (_) { /* ignore */ }
        return `<a href="${url}" target="_blank" rel="noopener noreferrer" class="chat-link url-pill">🔗 ${escapeHTML(displayUrl)}</a>`;
    });

    // Restore the original <a> blocks
    anchorPlaceholders.forEach((original, idx) => {
        out = out.replace(`%%ANCHOR_${idx}%%`, original);
    });

    // (d) Convert consecutive bullet lines to <ul><li>
    out = out.replace(/(?:(?:[•\-])\s*([^<\n]+?)(?:<br\s*\/?>|\n))+/gi, (match) => {
        const items = match
            .split(/(?:<br\s*\/?>|\n)/gi)
            .map(s => s.trim())
            .filter(s => s.startsWith("•") || s.startsWith("-"))
            .map(s => `<li>${s.replace(/^[•\-]\s*/, "").trim()}</li>`)
            .join("");
        return items ? `<ul>${items}</ul>` : match;
    });

    // (e) KEA/KCET code badges — match patterns like E005, E142, E007
    out = out.replace(
        /(🎯\s*<b>(?:KEA\s*\/\s*KCET Code|KCET Code|KEA Code):<\/b>\s*)(?:<span[^>]*>)?([A-Z]\d{3,4})(?:<\/span>)?/gi,
        '$1<span class="badge-code">$2</span>'
    );

    return out;
}

// ── 4. SUGGESTION CHIPS MANAGEMENT ───────────────────────────────────────────
/**
 * Renders chips into the suggestion strip from either the DEFAULT_CHIPS
 * constant or from an array of plain-text strings returned by the server.
 */
function renderSuggestionChips(chips) {
    const strip = document.querySelector(".suggestion-buttons");
    if (!strip) return;

    strip.innerHTML = "";

    chips.forEach((chip) => {
        const btn = document.createElement("button");
        btn.className = "suggestion-btn";

        if (typeof chip === "string") {
            // Server-returned plain-text chip label
            btn.textContent = chip;
            btn.setAttribute("onclick", `sendSuggestion(${JSON.stringify(chip)})`);
        } else {
            // Default chip object with { icon, label, text }
            btn.innerHTML = `<span class="btn-chip-icon">${chip.icon}</span> ${escapeHTML(chip.label)}`;
            btn.setAttribute("onclick", `sendSuggestion(${JSON.stringify(chip.text)})`);
        }

        strip.appendChild(btn);
    });
}

/** Lock all suggestion chip buttons (while a fetch is in-flight) */
function lockChips() {
    const chips = document.querySelectorAll(".suggestion-btn");
    chips.forEach(btn => {
        btn.disabled = true;
        btn.style.opacity = "0.45";
        btn.style.cursor  = "not-allowed";
    });
}

/** Unlock all suggestion chip buttons (after fetch completes) */
function unlockChips() {
    const chips = document.querySelectorAll(".suggestion-btn");
    chips.forEach(btn => {
        btn.disabled = false;
        btn.style.opacity = "";
        btn.style.cursor  = "";
    });
}

// ── 5. CONVERSATION FEED BUILDERS ────────────────────────────────────────────

/** Right-aligned user speech bubble */
function addUserMessage(text) {
    const card = document.createElement("div");
    card.classList.add("message-card", "user-card");
    card.innerHTML = `
        <div class="user-bubble">
            <div class="user-text">${escapeHTML(text)}</div>
            <span class="user-time">${getCurrentTime()}</span>
        </div>`;
    chatMessages.appendChild(card);
    scrollToBottom();
}

/** Left-aligned full-width AI response card */
function addBotMessage(htmlText, isError = false) {
    const card = document.createElement("div");
    card.classList.add("message-card", "bot-card");
    if (isError) card.classList.add("error-card");

    card.innerHTML = `
        <div class="card-avatar bot-avatar">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="3"/>
                <path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>
                <path d="m4.93 4.93 2.12 2.12m9.9 9.9 2.12 2.12M4.93 19.07l2.12-2.12m9.9-9.9 2.12-2.12"/>
            </svg>
        </div>
        <div class="card-body">
            <div class="card-author">
                <span class="author-name">CampusDesk AI</span>
                <span class="author-tag">${isError ? "Error Alert" : "Verified Admissions Guide"}</span>
            </div>
            <div class="card-content">
                ${renderBotResponse(htmlText)}
            </div>
            <div class="card-footer">
                <span class="message-time">${getCurrentTime()}</span>
                ${!isError ? `
                <button class="copy-btn" onclick="copyResponse(this)"
                        title="Copy response to clipboard" aria-label="Copy response">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
                         stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="9" y="9" width="13" height="13" rx="2" ry="2"/>
                        <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
                    </svg>
                    <span class="copy-label">Copy</span>
                </button>` : ""}
            </div>
        </div>`;

    chatMessages.appendChild(card);
    scrollToBottom();
}

// ── 6. LOADING INDICATOR (Animated 3 Dots) ───────────────────────────────────
function showLoading() {
    const card = document.createElement("div");
    card.classList.add("message-card", "bot-card", "loading-card");
    card.id = "loadingIndicator";
    card.innerHTML = `
        <div class="card-avatar bot-avatar">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="3"/>
                <path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>
                <path d="m4.93 4.93 2.12 2.12m9.9 9.9 2.12 2.12M4.93 19.07l2.12-2.12m9.9-9.9 2.12-2.12"/>
            </svg>
        </div>
        <div class="card-body">
            <div class="loading-dots">
                <div class="dot"></div>
                <div class="dot"></div>
                <div class="dot"></div>
            </div>
        </div>`;
    chatMessages.appendChild(card);
    scrollToBottom();
}

function removeLoading() {
    const el = document.getElementById("loadingIndicator");
    if (el) el.remove();
}

// ── 7. SEND BUTTON STATE HELPERS ─────────────────────────────────────────────
const SEND_ICON_HTML = `
    <svg class="send-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"
         stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <line x1="22" y1="2" x2="11" y2="13"/>
        <polygon points="22 2 15 22 11 13 2 9 22 2"/>
    </svg>`;

const SEND_SPINNER_HTML = `
    <svg class="send-icon spin-anim" viewBox="0 0 24 24" fill="none" stroke="currentColor"
         stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 2a10 10 0 0 1 10 10"/>
        <path d="M12 2v4"/>
    </svg>`;

function setSendBusy() {
    if (!sendButton) return;
    sendButton.disabled = true;
    sendButton.innerHTML = SEND_SPINNER_HTML;
    sendButton.setAttribute("aria-label", "Sending…");
}

function setSendReady() {
    if (!sendButton) return;
    sendButton.disabled = false;
    sendButton.innerHTML = SEND_ICON_HTML;
    sendButton.setAttribute("aria-label", "Send message");
}

// ── 8. COPY RESPONSE TO CLIPBOARD ────────────────────────────────────────────
function copyResponse(btn) {
    const card = btn.closest(".message-card");
    if (!card) return;
    const contentEl = card.querySelector(".card-content");
    if (!contentEl) return;

    const text = (contentEl.innerText || contentEl.textContent || "").trim();

    const onSuccess = () => {
        btn.classList.add("copied");
        const label = btn.querySelector(".copy-label");
        if (label) label.textContent = "Copied! ✓";
        showToast("Response copied to clipboard");
        setTimeout(() => {
            btn.classList.remove("copied");
            if (label) label.textContent = "Copy";
        }, 2000);
    };

    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(onSuccess).catch(() => _execCommandCopy(text, btn, onSuccess));
    } else {
        _execCommandCopy(text, btn, onSuccess);
    }
}

function _execCommandCopy(text, btn, onSuccess) {
    const ta = Object.assign(document.createElement("textarea"), {
        value: text,
        style: "position:fixed;opacity:0"
    });
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    try {
        if (document.execCommand("copy")) onSuccess();
        else console.error("execCommand copy returned false");
    } catch (e) {
        console.error("Fallback copy failed:", e);
    }
    document.body.removeChild(ta);
}

// ── 9. CLEAR CHAT HISTORY ────────────────────────────────────────────────────
function clearChat() {
    if (!chatMessages) return;

    chatMessages.innerHTML = `
        <div class="message-card bot-card" id="welcomeMessage">
            <div class="card-avatar bot-avatar">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="12" cy="12" r="3"/>
                    <path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>
                    <path d="m4.93 4.93 2.12 2.12m9.9 9.9 2.12 2.12M4.93 19.07l2.12-2.12m9.9-9.9 2.12-2.12"/>
                </svg>
            </div>
            <div class="card-body">
                <div class="card-author">
                    <span class="author-name">CampusDesk AI</span>
                    <span class="author-tag">Admissions Assistant</span>
                </div>
                <div class="card-content">
                    <p class="welcome-heading">👋 <b>Hello! Welcome to CampusDesk AI.</b></p>
                    <p class="welcome-desc">
                        I provide verified data on <b>100+ premier engineering institutions
                        across India</b> — including all 23 IITs, all 31 NITs, and 40+ premier
                        Karnataka Engineering Colleges.
                    </p>
                    <div class="welcome-topics">
                        <span class="topic-pill">📚 Branches &amp; Courses</span>
                        <span class="topic-pill">💰 Verified Fees</span>
                        <span class="topic-pill">🎯 Official KEA Codes</span>
                        <span class="topic-pill">🏛️ JoSAA Quota Policy</span>
                        <span class="topic-pill">🏠 Hostels &amp; Campus</span>
                        <span class="topic-pill">⚖️ College Comparisons</span>
                    </div>
                    <p class="welcome-hint">
                        Click any suggestion chip below or type your question naturally!
                    </p>
                </div>
                <div class="card-footer">
                    <span class="message-time" id="welcomeTime">${getCurrentTime()}</span>
                </div>
            </div>
        </div>`;

    // Restore the default chip strip
    renderSuggestionChips(DEFAULT_CHIPS);
    showToast("Chat history cleared");

    if (userInput) {
        userInput.value = "";
        userInput.style.height = "auto";
        userInput.focus();
    }
}

// ── 10. SUGGESTION CHIP CLICK HANDLER ────────────────────────────────────────
function sendSuggestion(questionText) {
    if (_isFetching) return;          // guard: ignore clicks during in-flight fetch
    if (!userInput) return;
    userInput.value = questionText;
    sendMessage();
}

// ── 11. MAIN SEND MESSAGE & API DISPATCH ─────────────────────────────────────
async function sendMessage() {
    if (_isFetching) return;          // prevent duplicate concurrent requests
    if (!userInput) return;

    const message = userInput.value.trim();

    // Validation: reject empty / whitespace-only input
    if (!message) {
        userInput.style.outline = "2px solid #ef4444";
        setTimeout(() => { userInput.style.outline = ""; }, 1000);
        return;
    }

    // ── Lock the UI ──────────────────────────────────────────────────────────
    _isFetching = true;
    userInput.value = "";
    userInput.style.height = "auto";
    userInput.disabled = true;        // prevent typing while waiting
    setSendBusy();
    lockChips();

    // ── Show message + loading ───────────────────────────────────────────────
    addUserMessage(message);
    showLoading();

    // ── Fetch response from Flask ────────────────────────────────────────────
    try {
        const res = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        removeLoading();

        if (!res.ok) {
            const errData = await res.json().catch(() => ({}));
            addBotMessage(
                errData.response || "❌ Server returned an error. Please try again.",
                true
            );
        } else {
            const data = await res.json();
            addBotMessage(data.response);

            // Update suggestion strip with contextual chips from the server
            if (Array.isArray(data.suggestions) && data.suggestions.length > 0) {
                renderSuggestionChips(data.suggestions);
            }
        }

    } catch (netErr) {
        removeLoading();
        addBotMessage(
            "❌ <b>Could not reach the server.</b><br>" +
            "Please make sure the Flask app is running.<br>" +
            "<i>Run: <code>python app.py</code> in your terminal.</i>",
            true
        );
        console.error("Network error:", netErr);
    }

    // ── Unlock the UI ────────────────────────────────────────────────────────
    _isFetching = false;
    userInput.disabled = false;
    setSendReady();
    unlockChips();
    userInput.focus();
}

// ── 12. TEXTAREA AUTO-RESIZE & KEYBOARD SHORTCUTS ────────────────────────────
if (userInput) {
    // Auto-grow up to 150px max height
    userInput.addEventListener("input", function () {
        this.style.height = "auto";
        this.style.height = Math.min(this.scrollHeight, 150) + "px";
    });

    // Enter → send (Shift+Enter → newline in textarea)
    userInput.addEventListener("keydown", function (e) {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
}

// ── 13. INITIALISE DEFAULT CHIPS ON PAGE LOAD ─────────────────────────────────
window.addEventListener("DOMContentLoaded", () => {
    renderSuggestionChips(DEFAULT_CHIPS);
});

// ── 14. CSS SPIN ANIMATION (injected for send-button spinner) ─────────────────
(function injectSpinnerCSS() {
    const style = document.createElement("style");
    style.textContent = `
        @keyframes _spin {
            to { transform: rotate(360deg); }
        }
        .spin-anim {
            animation: _spin 0.8s linear infinite;
            transform-origin: center;
        }
    `;
    document.head.appendChild(style);
})();
