const preview = document.querySelector("#preview");
const canvas = preview.querySelector("canvas");
const output = document.querySelector("#output");
const content = document.querySelector("#content");
const textField = document.querySelector("#text-field");
const entry = document.querySelector("#entry");
const sizeSlider = document.querySelector("#size");
const sizeLabel = document.querySelector("output");
const snippet = document.querySelector("#playground code");
const copyButton = document.querySelector("#copy");
const copyLabel = copyButton.querySelector("span");
const expandButton = document.querySelector("#expand");
const animation = document.querySelector("#animation");
const finishes = {
  color: "Original colors",
  glass: "Liquid Glass",
  obsidian: "Obsidian",
  frosted: "Frosted",
  crystal: "Crystal",
  chrome: "Chrome",
  adaptive: "Adaptive",
  liquid: "Liquid",
  ice: "Ice",
  diamond: "Diamond",
  gold: "Gold",
  holographic: "Holographic",
  iridescent: "Iridescent",
  neon: "Neon",
};

function glassLabel(text) {
  const label = document.createElement("span");
  label.className = "lf site-text";
  label.textContent = text;
  return label;
}

function setupOptions() {
  const groups = new Map();
  for (const [kind, group, name, label] of liquidCatalog) {
    if (!groups.has(group)) {
      const optgroup = document.createElement("optgroup");
      optgroup.label = group;
      content.append(optgroup);
      groups.set(group, optgroup);
    }
    groups.get(group).append(new Option(label, kind + ":" + name));
  }
  for (const [key, label] of Object.entries(finishes)) {
    const button = document.createElement("button");
    button.dataset.style = key;
    button.setAttribute("aria-pressed", key === "glass");
    const example = document.createElement("span");
    example.className =
      key === "color" ? "lf-emoji lf-smile lf-color" : "lf lf-" + key;
    if (key !== "color") example.textContent = "Aa";
    example.setAttribute("aria-hidden", "true");
    button.append(example, glassLabel(label));
    document.querySelector("#styles").append(button);
    document.querySelector("#finish").append(new Option(label, key));
  }
}
setupOptions();

const palettes = {
  aurora: ["#100c32", "#38259b", "#5855ff", "#a598ff", "#ffb5fd"],
  sunset: ["#260e32", "#891d60", "#fa5356", "#ff9556", "#ffe9b7"],
  ocean: ["#031431", "#003077", "#0878e8", "#64cbff", "#deefff"],
  graphite: ["#15151b"],
  snow: ["#eeeef5"],
};

function wave(distance, rise, fall) {
  const spread = distance < 0 ? rise : fall;
  return Math.exp(-Math.abs(distance) / spread);
}

// All three palettes share the same light map.
function createLightMap(width, height) {
  const map = new Float32Array(width * height);
  for (let column = 0; column < width; column++) {
    const x = column / width;
    const crest =
      0.55 + 0.23 * Math.cos(5.5 * x - 1.6) + 0.14 * Math.sin(x * 6);
    const fold = 0.44 + 0.26 * Math.sin(5.6 * x - 0.4);
    const rear = 0.19 + 0.32 * Math.sin(4.5 * x + 0.55);
    for (let row = 0; row < height; row++) {
      const y = row / height;
      const light =
        0.12 +
        0.48 * x +
        0.35 * y +
        1.35 * wave(y - rear, 0.16, 0.035) * (1 - x) +
        (0.65 + 1.5 * x) * wave(y - fold, 0.22, 0.012) +
        (1.6 + 1.6 * x) * wave(y - crest, 0.12, 0.04) +
        1.25 * wave(y - crest - 0.095, 0.055, 0.23) +
        1.7 * wave(y - 1.11 + 0.45 * x * x, 0.06, 0.22);
      map[row * width + column] = Math.min(1, light / 4);
    }
  }
  return map;
}

canvas.width = 1440;
canvas.height = 720;
const context = canvas.getContext("2d");
const lightMap = createLightMap(canvas.width, canvas.height);

function drawTheme(theme) {
  preview.dataset.background = theme;
  const palette = palettes[theme];
  if (palette.length === 1) {
    context.fillStyle = palette[0];
    context.fillRect(0, 0, canvas.width, canvas.height);
    return;
  }

  const colors = palette.map((hex) =>
    hex
      .slice(1)
      .match(/../g)
      .map((pair) => parseInt(pair, 16)),
  );
  const pixels = context.createImageData(canvas.width, canvas.height);
  for (let index = 0; index < lightMap.length; index++) {
    const position = lightMap[index] * (colors.length - 1);
    const lower = Math.min(Math.floor(position), colors.length - 2);
    const fraction = position - lower;
    const grain = Math.random() * 3 - 1.5;
    const offset = index * 4;
    for (let channel = 0; channel < 3; channel++) {
      const start = colors[lower][channel];
      const end = colors[lower + 1][channel];
      pixels.data[offset + channel] = start + (end - start) * fraction + grain;
    }
    pixels.data[offset + 3] = 255;
  }
  context.putImageData(pixels, 0, 0);
}

function symbolFor([kind, , name, label], style) {
  const icon = document.createElement("i");
  icon.className = "lf-" + kind + " lf-" + name + " lf-" + style;
  icon.setAttribute("role", "img");
  icon.setAttribute("aria-label", label);
  return icon;
}

function updateColorOption() {
  const color = document.querySelector('[data-style="color"]');
  color.hidden = !content.value.startsWith("emoji:");
  if (color.hidden && color.getAttribute("aria-pressed") === "true") {
    color.setAttribute("aria-pressed", "false");
    document
      .querySelector('[data-style="glass"]')
      .setAttribute("aria-pressed", "true");
  }
}

function createSample() {
  updateColorOption();
  const variant = document.querySelector('#styles [aria-pressed="true"]')
    .dataset.style;
  const isText = content.value === "text";
  textField.hidden = !isText;
  if (isText) {
    const span = document.createElement("span");
    span.className = "lf lf-" + variant;
    span.textContent = entry.value;
    span.style.fontFamily = "Arial, sans-serif";
    span.style.lineHeight = "1.18";
    span.style.whiteSpace = "pre";
    return span;
  }

  const item = liquidCatalog.find(
    ([kind, , name]) => kind + ":" + name === content.value,
  );
  return symbolFor(item, variant);
}

function fitSample(sample) {
  const requested = sizeSlider.valueAsNumber;
  sample.style.fontSize = requested + "px";
  const bounds = sample.getBoundingClientRect();
  const spinning = animation.value === "spin";
  const width = spinning
    ? Math.hypot(bounds.width, bounds.height)
    : bounds.width;
  const height = spinning ? width : bounds.height;
  const scale = Math.min(
    1,
    (preview.clientWidth * 0.89) / Math.max(1, width),
    (preview.clientHeight - 120) / Math.max(1, height),
  );
  const size = Math.max(14, Math.floor(requested * scale));
  if (
    size < 44 &&
    sample.matches(".lf-glass.lf, .lf-liquid.lf, .lf-frosted.lf")
  ) {
    sample.style.color =
      preview.dataset.background === "snow" ? "#14142d" : "#fff";
  }
  if (sample.classList.contains("lf") && requested * scale < size) {
    const limit = spinning
      ? Math.min(preview.clientHeight - 120, preview.clientWidth * 0.89) * 0.7
      : preview.clientWidth * 0.89;
    sample.style.maxWidth = Math.floor(limit) + "px";
    sample.style.whiteSpace = "pre-wrap";
    sample.style.overflowWrap = "anywhere";
    sample.style.textAlign = "center";
  }
  sample.style.fontSize = size + "px";
  sizeLabel.value = size + " px";
  sizeSlider.setAttribute(
    "aria-valuetext",
    requested + " px, preview " + size + " px",
  );
  const progress =
    (requested - sizeSlider.min) / (sizeSlider.max - sizeSlider.min);
  sizeSlider.style.setProperty("--progress", progress * 100 + "%");
}

function refreshSample() {
  const sample = createSample();
  output.replaceChildren(sample);
  fitSample(sample);
  if (animation.value) sample.classList.add("lf-" + animation.value);
  snippet.textContent = sample.outerHTML;
  copyLabel.textContent = "Copy";
}

async function copySample() {
  try {
    await navigator.clipboard.writeText(snippet.textContent);
    copyLabel.textContent = "Copied!";
  } catch {
    window.getSelection().selectAllChildren(snippet);
    copyLabel.textContent = "Copy manually";
  }
}

function bindChoices(group, onSelect) {
  const buttons = group.querySelectorAll("button");
  for (const button of buttons) {
    button.addEventListener("click", () => {
      for (const choice of buttons) {
        choice.setAttribute("aria-pressed", choice === button);
      }
      onSelect(button);
    });
  }
}

function setupFullscreen() {
  expandButton.hidden = !document.fullscreenEnabled;
  expandButton.addEventListener("click", async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await preview.requestFullscreen();
    } catch {
      expandButton.title = "Fullscreen unavailable";
    }
  });
  document.addEventListener("fullscreenchange", () => {
    const label = document.fullscreenElement ? "Exit fullscreen" : "Enter fullscreen";
    expandButton.title = label;
    expandButton.setAttribute("aria-label", label);
  });
}

for (const button of document.querySelectorAll("#themes button")) {
  const colors = palettes[button.dataset.theme];
  button.style.background =
    colors.length === 1
      ? colors[0]
      : "linear-gradient(145deg," + colors.join(",") + ")";
  button.setAttribute(
    "aria-pressed",
    button.getAttribute("aria-pressed") === "true",
  );
}
bindChoices(document.querySelector("#themes"), (button) => {
  drawTheme(button.dataset.theme);
  refreshSample();
});
bindChoices(document.querySelector("#styles"), refreshSample);
content.addEventListener("change", () => {
  if (content.value.startsWith("emoji:")) {
    document.querySelector('[data-style="glass"]').click();
  } else refreshSample();
});
entry.addEventListener("input", refreshSample);
sizeSlider.addEventListener("input", refreshSample);
copyButton.addEventListener("click", copySample);
animation.addEventListener("change", refreshSample);
setupFullscreen();
drawTheme("aurora");
const hero = document.querySelector(".hero canvas");
hero.width = canvas.width;
hero.height = canvas.height;
hero.getContext("2d").drawImage(canvas, 0, 0);
new ResizeObserver(() => {
  if (preview.clientWidth) refreshSample();
}).observe(preview);
