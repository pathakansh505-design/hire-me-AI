const API_URL = "http://127.0.0.1:8001/api/chat";
const $ = (id) => document.getElementById(id);
const log = $("log");
const input = $("q");

/* ---------- Page content from context.md ---------- */
function bullets(text = "") {
  return text.replace(/^- /gm, "• ");
}

function element(tag, text) {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
}

function showContact(text = "") {
  const box = $("contactText");
  box.textContent = "";
  text.split("\n").forEach((line) => {
    const match = line.match(/^- ([^:]+): (.+)$/);
    if (!match) return;
    const [, label, value] = match;
    const isLink = value.startsWith("http");
    const isMail = value.includes("@");
    const item = element(isLink || isMail ? "a" : "span", isLink ? label : value);
    if (isLink) item.href = value;
    if (isMail) item.href = "mailto:" + value;
    if (!isLink && !isMail) item.textContent = label + ": " + value;
    box.append(item, "\n");
  });
}

async function loadContent() {
  try {
    const res = await fetch("context.md", { cache: "no-store" });
    if (!res.ok) throw new Error("context.md " + res.status);
    const md = (await res.text()).replace(/\r/g, "");

    const sections = {};
    md.split(/^## /m).slice(1).forEach((block) => {
      const [title, ...body] = block.split("\n");
      sections[title.trim()] = body.join("\n").trim();
    });

    const name = md.match(/^# (.+)$/m)[1].trim();
    const summary = sections["Summary"] || "";
    $("name").textContent = name;
    $("logo").textContent = name;
    document.title = name + " | AI Portfolio";
    $("greet").textContent = `Hi! I’m ${name}’s AI assistant. Ask me about projects, skills or education.`;
    $("intro").textContent = summary.split(". ")[0].replace(/\.$/, "") + ".";
    $("aboutText").textContent = summary;
    $("skillsText").textContent = bullets(sections["Skills"]);
    $("educationText").textContent = sections["Education"] || "";
    $("achievementsText").textContent = bullets(
      [sections["Certifications and achievements"], sections["Campus activities"]]
        .filter(Boolean)
        .join("\n")
    );
    showContact(sections["Contact"]);

    (sections["Projects"] || "").split(/^### /m).slice(1).forEach((block) => {
      const [title, ...body] = block.split("\n");
      const card = document.createElement("article");
      card.className = "glass";
      card.append(element("b", title.trim()), element("p", body.join("\n").trim()));
      $("projectList").append(card);
    });
  } catch (err) {
    console.error(err);
    $("aboutText").textContent = "Content could not be loaded.";
  }
}

/* ---------- Chat ---------- */
const history = []; // cleared on page refresh

async function getReply(question) {
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, history: history.slice(-6) }),
    });
    if (res.status === 429) return "Too many questions. Please wait a minute.";
    if (!res.ok) {
      console.error(res.status, await res.text());
      return "Something went wrong (error " + res.status + "). Please try again.";
    }
    const { answer } = await res.json();
    history.push(
      { role: "user", content: question },
      { role: "assistant", content: answer.slice(0, 1000) }
    );
    return answer;
  } catch (err) {
    console.error(err);
    return "I can’t reach the server right now. Please try again later.";
  }
}

function add(text, mine) {
  const p = element("p", text);
  p.className = mine ? "msg me" : "msg";
  log.appendChild(p);
  log.scrollTop = log.scrollHeight;
  return p;
}

async function send(text) {
  add(text, true);
  const bubble = add("Typing…", false);
  bubble.textContent = await getReply(text);
  log.scrollTop = log.scrollHeight;
}

$("form").addEventListener("submit", (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  input.value = "";
  send(text);
});

document.querySelectorAll(".chips button").forEach((b) =>
  b.addEventListener("click", () => send(b.textContent))
);

$("focusChat").addEventListener("click", () => input.focus());

loadContent();