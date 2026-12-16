// Paste into the browser's console on any site: prints the type of its title and its text as the browser drew them.
// Copy the numbers into the "title" and "text" parts of a reference (ledger/README.md). A number read here is "measured"; a guess from a picture is "by eye".
(() => {
  const seen = [...document.querySelectorAll("body *")].filter((e) => {
    const own = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim().length > 1), b = e.getBoundingClientRect();
    return own && b.width > 4 && b.top < innerHeight && b.bottom > 0 && getComputedStyle(e).visibility === "visible";
  });
  const read = (e) => {
    const s = getComputedStyle(e), px = parseFloat(s.fontSize), words = e.textContent.trim().split(/\s+/).length;
    return { is: s.fontFamily.split(",")[0].replace(/["']/g, ""), px, vw: +((px / innerWidth) * 100).toFixed(2), weight: +s.fontWeight,
      track_em: +((parseFloat(s.letterSpacing) || 0) / px).toFixed(3), line_height: +(parseFloat(s.lineHeight) / px || 1.2).toFixed(2), case: s.textTransform === "none" ? "sentence" : s.textTransform, words };
  };
  const bySize = [...seen].sort((a, b) => parseFloat(getComputedStyle(b).fontSize) - parseFloat(getComputedStyle(a).fontSize));
  const text = seen.filter((e) => e.textContent.trim().split(/\s+/).length > 7 && parseFloat(getComputedStyle(e).fontSize) < 32)[0];
  const out = { screen: innerWidth, title: bySize[0] && read(bySize[0]), text: text && read(text) };
  console.log(JSON.stringify(out, null, 1));
  return out;
})();
