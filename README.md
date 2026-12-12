# ![LiquidFont in glass lettering with seven glass emojis](docs/preview.png)

<p align="center">
  <strong>Give text, icons and emojis a glass finish with a few CSS classes.</strong><br>
  Highlights follow each shape and leave the background visible.
</p>

<p align="center">
  <img src="docs/readme/200.png" height="36" align="middle" alt="200">&nbsp;icons &ensp;·&ensp;
  <img src="docs/readme/57.png" height="36" align="middle" alt="57">&nbsp;emojis &ensp;·&ensp;
  <img src="docs/readme/13.png" height="36" align="middle" alt="13">&nbsp;finishes &ensp;·&ensp;
  <img src="docs/readme/8.png" height="36" align="middle" alt="8">&nbsp;animations
</p>

**Try it offline.** Open [Site](https://alexx307.github.io/LiquidFont/) in your browser to explore the catalog, switch backgrounds and copy the HTML.

## <img src="docs/readme/download.png" width="32" align="middle" alt=""> Install

From your app, install the local LiquidFont folder. Adjust the path if needed.

```sh
npm install ../LiquidFont
```

With a bundler that supports CSS imports, add this to your entry file.

```js
import "@alexx307/liquidfont";
import "@alexx307/liquidfont/relief"; // Optional SVG highlights
```

## <img src="docs/readme/rocket.png" width="32" align="middle" alt=""> Usage

<img src="docs/readme/usage.png" width="314" alt="A glass 144 FPS counter, a gold home icon and a smiling glass emoji">

```html
<span class="lf lf-glass">144 FPS</span>
<i class="lf-icon lf-home lf-gold" role="img" aria-label="Home"></i>
<i class="lf-emoji lf-smile lf-glass" role="img" aria-label="Smile"></i>
```

Try `lf-cool` for sunglasses or `lf-love` for heart eyes. Add `lf-float` for a gentle floating animation.

---

<p align="center">
  <a href="docs/installation.md">Plain HTML setup</a> &ensp;·&ensp;
  <a href="downloads/LiquidFont.zip">Download ZIP</a> &ensp;·&ensp;
  <a href="lib/icons/LICENSE-Tabler.txt">Tabler Icons license</a>
</p>
