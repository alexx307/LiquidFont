# LiquidFont for plain HTML

Place `liquidfont.css` and the optional `liquidfont.js` next to your HTML file. Add these lines to the document head.

```html
<link rel="stylesheet" href="liquidfont.css">
<script defer src="liquidfont.js"></script>
```

Use the classes in the body of your page.

```html
<span class="lf lf-glass">144 FPS</span>
<i class="lf-icon lf-home lf-gold lf-2x" role="img" aria-label="Home"></i>
<i class="lf-emoji lf-smile lf-glass lf-beat" role="img" aria-label="Smile"></i>
```

For small text, choose a text color that contrasts with the background. For emojis, switch from `lf-glass` to `lf-color` for the original colors or `lf-dark` for dark glass.

Keep the included Tabler Icons license when redistributing the icons.
