const assert = require("node:assert/strict");
const { chromium } = require("playwright-core");
const { pathToFileURL } = require("node:url");
const { resolve } = require("node:path");
const { readFile } = require("node:fs/promises");

const localPage = pathToFileURL(resolve("index.html")).href;

async function checkCatalog(page) {
  for (const [route, count] of [
    ["icons", 200],
    ["emojis", 57],
  ]) {
    await page.click('nav a[href="#' + route + '"]');
    await page.waitForSelector("#results button");
    assert.equal(await page.locator("#results button").count(), count);
    assert.equal(await page.textContent("#count"),count+" results");
    assert.equal(await page.locator("#results button").first().innerText(),route==="icons"?"Home":"Smile");
    await page.evaluate(async () => {
      for (const icon of document.querySelectorAll("#results i")) {
        const mask = getComputedStyle(icon, "::before").maskImage;
        if (!mask.startsWith('url("data:image/svg+xml,'))
          throw Error(icon.className);
        const image = new Image();
        image.src = mask.slice(5, -2);
        await image.decode();
        if (icon.matches(".lf-emoji")) {
          const pane = getComputedStyle(icon, "::before").backgroundImage;
          if (!pane.includes("lf-silver")) throw Error(icon.className);
          image.src = pane.slice(5, -2);
          await image.decode();
        }
      }
    });
    await page.selectOption("#category", { index: 1 });
    assert.ok((await page.locator("#results button").count()) < count);
    await page.selectOption("#category", "");
    await page.fill("#search", "no-match-xyz");
    assert.ok(await page.isVisible("#empty"));
    await page.fill("#search", route === "icons" ? "heart" : "lf-smile");
    assert.equal(await page.locator("#results button").count(), 1);
  }
  for (const [query, name] of [
    ["😎", "cool"],
    ["🥹", "pleading"],
    ["❤️", "heart"],
    ["👍🏽", "thumb-up"],
    ["rolling on the floor", "rofl"],
  ]) {
    await page.fill("#search", query);
    assert.deepEqual(
      await page
        .locator("#results button")
        .evaluateAll((buttons) => buttons.map((button) => button.title)),
      ["lf-" + name],
    );
  }
  await page.click("#mode");
  assert.equal(await page.inputValue("#finish"), "glass");
  assert(await page.isVisible("h1 .lf-obsidian"));
  assert(await page.isVisible("#mode .lf-moon"));
  await page.reload();
  await page.waitForSelector("#results button");
  assert.equal(await page.locator("html").getAttribute("data-mode"), "light");
  await page.click("#results button");
  const [glass] = await Promise.all([
    page.waitForEvent("download"),
    page.click("#svg-file"),
  ]);
  assert.match(await readFile(await glass.path(), "utf8"), /lf-reflection/);
  await page.keyboard.press("Escape");
  await page.selectOption("#finish", "gold");
  await page.click("#mode");
  assert.equal(await page.inputValue("#finish"), "gold");
  await page.click("#results button");
  await page.click("#copy-icon");
  assert.equal(
    await page.evaluate(() => window.copied),
    await page.textContent("#markup"),
  );
  const [file] = await Promise.all([
    page.waitForEvent("download"),
    page.click("#svg-file"),
  ]);
  assert.match(
    await readFile(await file.path(), "utf8"),
    /<svg[\s\S]*lf-paint[\s\S]*<\/svg>/,
  );
  await page.click("#customize");
  await page.waitForSelector("#output .lf-emoji.lf-gold");
}

async function checkWorkshop(page) {
  const snippets = [];
  await page.selectOption("#content", "text");
  await page.click('[data-style="glass"]');
  await page.locator("#size").fill("14");
  for (const [theme, ink] of [
    ["graphite", "rgb(255, 255, 255)"],
    ["snow", "rgb(20, 20, 45)"],
  ]) {
    await page.click('[data-theme="' + theme + '"]');
    const inkStyle = await page
      .locator("#output .lf")
      .evaluate((el) => getComputedStyle(el).color);
    assert.equal(inkStyle, ink);
    await page.click("#copy");
    snippets.push(await page.evaluate(() => window.copied));
  }
  await page.setViewportSize({ width: 320, height: 760 });
  await page.fill("#entry", "W".repeat(60));
  const fits = await page
    .locator("#output .lf")
    .evaluate(
      (el) =>
        el.offsetWidth <= document.querySelector("#preview").clientWidth &&
        parseFloat(getComputedStyle(el).fontSize) >= 14,
    );
  assert(fits);
  await page.setViewportSize({ width: 1280, height: 860 });

  for (const type of ["text", "icon:gpu", "emoji:smile"]) {
    await page.selectOption("#content", type);
    if (type === "text") await page.fill("#entry", "<FPS> & 60");
    await page.locator("#size").fill("84");
    for (const style of await page.locator("#styles button:visible").all()) {
      await style.click();
      assert(
        await page
          .locator("#output .lf-" + (await style.getAttribute("data-style")))
          .count(),
      );
    }
    for (const option of await page.locator("#animation option").all()) {
      const motion = await option.getAttribute("value");
      await page.selectOption("#animation", motion);
      const animated = await page
        .locator("#output")
        .evaluate((el) => el.getAnimations({ subtree: true }).length);
      assert.equal(animated, motion ? 1 : 0);
    }
    await page.click("#copy");
    const code = await page.evaluate(() => window.copied);
    assert.equal(code, await page.innerHTML("#output"));
    if (type === "text") assert(code.includes("&lt;FPS&gt; &amp; 60"));
    snippets.push(code);
  }
  await page.emulateMedia({ reducedMotion: "reduce" });
  assert.equal(
    await page
      .locator("#output")
      .evaluate((el) => el.getAnimations({ subtree: true }).length),
    0,
  );
  for (const theme of await page.locator("#themes button").all())
    await theme.click();
  await page.click("#expand");
  await page.waitForFunction(() => !!document.fullscreenElement);
  await page.click("#expand");
  await page.waitForFunction(() => !document.fullscreenElement);
  return snippets;
}

async function checkLibrary(browser, snippets) {
  for (const relief of [false, true]) {
    const page = await browser.newPage();
    await page.setContent(snippets.join(""));
    await page.addStyleTag({ path: "lib/liquidfont.css" });
    if (relief) await page.addScriptTag({ path: "lib/liquidfont.js" });
    assert.equal(await page.locator("#lf-relief").count(), Number(relief));
    const valid = await page.evaluate(() =>
      Array.from(document.querySelectorAll("body > .lf, body > i")).every(
        (el) => el.offsetWidth && el.offsetHeight,
      ),
    );
    assert(valid);
    const small = await page
      .locator(".lf-glass")
      .first()
      .evaluate((el) => {
        const css = getComputedStyle(el);
        return [css.webkitTextStrokeWidth, css.webkitTextFillColor];
      });
    assert.equal(small[0], "0px");
    assert.notEqual(small[1], "rgba(0, 0, 0, 0)");
    await page.close();
  }
}

async function run() {
  const browser = await chromium.launch({
    channel: process.env.BROWSER_CHANNEL || "msedge",
  });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.setDefaultTimeout(6000);
    page.on("pageerror", (error) => errors.push(String(error)));
    await page.addInitScript(() =>
      Object.defineProperty(navigator, "clipboard", {
        value: { writeText: async (text) => (window.copied = text) },
      }),
    );
    await page.goto(localPage+"#atelier");
    await page.waitForSelector("#playground:not([hidden])");
    assert.equal(await page.locator("html").getAttribute("lang"), "en");
    assert.equal(await page.locator("nav").getByText("Playground").count(), 1);
    await page.goto(localPage);
    await page.waitForSelector("header .lf-sun");
    assert.equal(await page.locator("nav .lf-icon, nav .lf-emoji").count(), 5);
    assert(await page.isVisible("h1 .lf-frosted"));
    await page.click('header a[href="#install"]');
    await page.click("#copy-install");
    const installedFrom = resolve(".").replaceAll("\\", "/");
    const command = await page.evaluate(() => window.copied);
    assert.equal(command, 'npm install "' + installedFrom + '"');
    await checkCatalog(page);
    await checkLibrary(browser, await checkWorkshop(page));
    for (const width of [1280, 768, 390, 320]) {
      await page.setViewportSize({ width, height: 860 });
      for (const route of [
        "home",
        "icons",
        "emojis",
        "playground",
        "documentation",
        "install",
      ]) {
        await page.click('header a[href="#' + route + '"]');
        await page.waitForFunction(
          (hash) => location.hash === "#" + hash,
          route,
        );
        assert(
          await page.evaluate(
            () => document.documentElement.scrollWidth <= innerWidth,
          ),
          route + " " + width,
        );
      }
    }
    assert.deepEqual(errors, []);
    console.log("Catalog, playground and library checks passed.");
  } finally {
    await browser.close();
  }
}
run();
