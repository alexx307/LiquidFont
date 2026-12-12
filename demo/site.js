const search = document.querySelector("#search");
const category = document.querySelector("#category");
const finish = document.querySelector("#finish");
const results = document.querySelector("#results");
const detail = document.querySelector("dialog");
const markup = document.querySelector("#markup");
const copyIcon = document.querySelector("#copy-icon");
const copyIconLabel = copyIcon.querySelector("span");
const mode = document.querySelector("#mode");
const svgFile = document.querySelector("#svg-file");
let collection = "icon";
const selectedFinishes = {};

function setupInstallCommand() {
  const command = document.querySelector("#npm-command");
  const button = document.querySelector("#copy-install");
  if (location.protocol === "file:" && !location.host) {
    const folder = decodeURIComponent(new URL(".", location.href).pathname)
      .replace(/^\/(?=[A-Za-z]:\/)/, "")
      .replace(/\/$/, "");
    if (/^[\p{L}\p{N} ._:/()-]+$/u.test(folder)) {
      command.textContent = 'npm install "' + folder + '"';
      document.querySelector("#npm-help").textContent =
        "Run this command from your app’s folder. npm links your project to this local copy of LiquidFont, so keep the folder in place.";
    }
  }
  button.addEventListener("click", async () => {
    const label = button.querySelector("span");
    try {
      await navigator.clipboard.writeText(command.textContent);
      label.textContent = "Copied!";
    } catch {
      window.getSelection().selectAllChildren(command);
      label.textContent = "Copy manually";
    }
  });
}

function setMode(theme) {
  document.documentElement.dataset.mode = theme;
  const dark = theme === "dark";
  if (collection === "icon" && !selectedFinishes.icon) {
    finish.value = dark ? "glass" : "obsidian";
    if (!document.querySelector("#catalog").hidden) filterCatalog();
  }
  mode.title = dark ? "Switch to light mode" : "Switch to dark mode";
  mode.setAttribute("aria-label", mode.title);
  const symbol = mode.querySelector("i");
  symbol.classList.toggle("lf-sun", dark);
  symbol.classList.toggle("lf-moon", !dark);
  for (const element of document.querySelectorAll("[data-liquid]")) {
    element.classList.toggle("lf-frosted", dark);
    element.classList.toggle("lf-obsidian", !dark);
  }
}

let theme = "dark";
try {
  theme = localStorage.getItem("liquidfont-mode") || theme;
} catch {
  // Local storage may be disabled for file URLs.
}
setMode(theme);
mode.addEventListener("click", () => {
  theme = theme === "dark" ? "light" : "dark";
  setMode(theme);
  try {
    localStorage.setItem("liquidfont-mode", theme);
  } catch {}
});

function exportSvg(icon, name) {
  const property = icon.matches(".lf-emoji.lf-glass")
    ? "--lf-pane"
    : "--lf-mask";
  const mask = getComputedStyle(icon, "::before").getPropertyValue(property);
  const encoded = mask.match(/data:image\/svg\+xml,([^"]+)/)[1];
  const original = decodeURIComponent(encoded);
  const svg = icon.classList.contains("lf-emoji")
    ? original
    : original.replace("</svg>", "<!--" + tablerLicense + "--></svg>");
  svgFile.href = URL.createObjectURL(
    new Blob([svg], { type: "image/svg+xml" }),
  );
  const glass = property === "--lf-pane";
  svgFile.querySelector("span").textContent = glass ? "Glass SVG ↓" : "Raw SVG ↓";
  svgFile.download = "lf-" + name + (glass ? "-glass.svg" : ".svg");
}

function showDetail(item, style) {
  const [kind, group, name, label] = item;
  const icon = symbolFor(item, style);
  document.querySelector("#name").textContent = label;
  document.querySelector("#symbol").replaceChildren(icon);
  markup.textContent = icon.outerHTML;
  copyIconLabel.textContent = "Copy HTML";
  document.querySelector("#customize").onclick = () => {
    content.value = kind + ":" + name;
    animation.value = "";
    document.querySelector('[data-style="' + style + '"]').click();
    detail.close();
  };
  detail.showModal();
  exportSvg(icon, name);
}

detail.addEventListener("close", () => URL.revokeObjectURL(svgFile.href));
copyIcon.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(markup.textContent);
    copyIconLabel.textContent = "Copied!";
  } catch {
    window.getSelection().selectAllChildren(markup);
    copyIconLabel.textContent = "Copy manually";
  }
});

function card(item, style) {
  const button = document.createElement("button");
  const icon = symbolFor(item, style);
  icon.setAttribute("aria-hidden", "true");
  button.append(icon, glassLabel(item[3]));
  button.title = "lf-" + item[2];
  button.addEventListener("click", () => showDetail(item, style));
  return button;
}

function normalize(text) {
  return text
    .toLowerCase()
    .replaceAll("œ", "oe")
    .normalize("NFD")
    .replace(/[\p{M}\p{Emoji_Modifier}]/gu, "")
    .trim();
}

function filterCatalog() {
  const query = normalize(search.value);
  const items = liquidCatalog.filter(
    ([kind, group, name, label, aliases]) =>
      kind === collection &&
      (!category.value || category.value === group) &&
      normalize([label, "lf-" + name, group, aliases].join(" ")).includes(
        query,
      ),
  );
  results.replaceChildren(...items.map((item) => card(item, finish.value)));
  document.querySelector("#count").textContent =
    items.length + " result" + (items.length === 1 ? "" : "s");
  document.querySelector("#empty").hidden = items.length !== 0;
}

function openCatalog(kind) {
  collection = kind;
  finish.querySelector('[value="color"]').hidden = kind !== "emoji";
  finish.value =
    selectedFinishes[kind] ||
    (kind === "emoji" || theme === "dark" ? "glass" : "obsidian");
  search.value = "";
  search.placeholder =
    kind === "emoji"
      ? "Search by name, class or emoji 😎"
      : "Search by name or class…";
  document.querySelector("#collection").textContent =
    kind === "icon" ? "Icons" : "Emojis";
  const categories = new Set(
    liquidCatalog.filter((item) => item[0] === kind).map((item) => item[1]),
  );
  category.replaceChildren(new Option("All categories", ""));
  for (const group of categories) category.append(new Option(group, group));
  filterCatalog();
}

function navigate() {
  const legacyRoutes = new Map([
    ["accueil", "home"],
    ["icones", "icons"],
    ["atelier", "playground"],
    ["telechargement", "install"],
  ]);
  const hash = location.hash.slice(1);
  const route = legacyRoutes.get(hash) ?? hash;
  const isCatalog = route === "icons" || route === "emojis";
  const pages = Array.from(document.querySelectorAll("main > section"));
  const page = isCatalog
    ? "catalog"
    : pages.some((section) => section.id === route && route !== "catalog")
      ? route
      : "home";
  if (detail.open) detail.close();
  for (const section of pages) section.hidden = section.id !== page;
  for (const link of document.querySelectorAll("nav a")) {
    if (link.hash === "#" + (isCatalog ? route : page))
      link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  if (isCatalog) openCatalog(route === "icons" ? "icon" : "emoji");
  if (page === "playground") refreshSample();
  window.scrollTo(0, 0);
}

const featured = [
  ["heart", "iridescent"],
  ["gamepad", "glass"],
  ["smile", "glass"],
  ["bolt", "ice"],
  ["ghost", "holographic"],
  ["crown", "gold"],
  ["rocket", "chrome"],
  ["fire", "glass"],
];
for (const [name, style] of featured) {
  const item = liquidCatalog.find((item) => item[2] === name);
  document.querySelector("#featured").append(card(item, style));
}
document.querySelector("#finishes").textContent = Object.keys(finishes)
  .filter((key) => key !== "color")
  .map((key) => "lf-" + key)
  .join(" · ");
document.querySelector("#motions").textContent = Array.from(animation.options)
  .slice(1)
  .map((option) => "lf-" + option.value)
  .join(" · ");
search.addEventListener("input", filterCatalog);
category.addEventListener("change", filterCatalog);
finish.addEventListener("change", () => {
  selectedFinishes[collection] = finish.value;
  filterCatalog();
});
window.addEventListener("hashchange", navigate);
setupInstallCommand();
navigate();
