(() => {
  if (typeof document === "undefined") return;

  function installRelief() {
    if (document.getElementById("lf-relief")) return;

    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("width", "0");
    svg.setAttribute("height", "0");
    svg.style.position = "absolute";
    svg.innerHTML = `
      <filter id="lf-relief" color-interpolation-filters="sRGB">
        <feComponentTransfer in="SourceAlpha" result="shape">
          <feFuncA type="linear" slope="12"/>
        </feComponentTransfer>
        <feGaussianBlur in="shape" stdDeviation="3" result="height"/>
        <feSpecularLighting in="height" surfaceScale="7" specularConstant="1.6" specularExponent="13" lighting-color="#fff" result="shine">
          <feDistantLight azimuth="235" elevation="36"/>
        </feSpecularLighting>
        <feSpecularLighting in="height" surfaceScale="6" specularConstant="1.2" specularExponent="18" lighting-color="#ddeaff" result="rim">
          <feDistantLight azimuth="55" elevation="32"/>
        </feSpecularLighting>
        <feMerge result="lights">
          <feMergeNode in="shine"/>
          <feMergeNode in="rim"/>
        </feMerge>
        <feComposite in="lights" in2="shape" operator="in" result="highlights"/>
        <feMerge>
          <feMergeNode in="SourceGraphic"/>
          <feMergeNode in="highlights"/>
        </feMerge>
      </filter>
    `;

    // Limiter les reflets aux traits assez épais pour conserver leurs ouvertures.
    const textFilter = svg.firstElementChild.cloneNode(true);
    textFilter.id = "lf-text-relief";
    const lighting = textFilter.querySelector('[result="highlights"]');
    lighting.insertAdjacentHTML(
      "beforebegin",
      `
      <feComponentTransfer in="height" result="core">
        <feFuncA type="linear" slope="7" intercept="-4.8"/>
      </feComponentTransfer>
      <feGaussianBlur in="core" stdDeviation="3" result="softCore"/>
      <feComponentTransfer in="softCore" result="wideStrokes">
        <feFuncA type="linear" slope="3"/>
      </feComponentTransfer>
      <feComposite in="lights" in2="wideStrokes" operator="in" result="textLights"/>
    `,
    );
    lighting.setAttribute("in", "textLights");
    svg.append(textFilter);
    document.body.append(svg);
    document.documentElement.style.setProperty(
      "--lf-text-light",
      'url("#lf-text-relief")',
    );
    document.documentElement.style.setProperty(
      "--lf-light",
      'url("#lf-relief")',
    );
  }

  if (document.body) {
    installRelief();
  } else {
    document.addEventListener("DOMContentLoaded", installRelief, {
      once: true,
    });
  }
})();
