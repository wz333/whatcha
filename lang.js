// The language menu, and opening the pages in the visitor's language. Only the
// English addresses (the ones the app and the App Store link to) send a visitor on: to the
// language last chosen from the menu, else the first of the browser's that has a page.
// A translated address always shows its own language.
(() => {
  const key = "whatcha.language";
  const codes = ["en", "zh-Hans", "zh-Hant", "ja", "es", "ko"];

  function code(tag) {
    const t = tag.toLowerCase();
    if (/^zh\b/.test(t)) {
      if (t.includes("hans")) return "zh-Hans";
      return /hant|-(tw|hk|mo)\b/.test(t) ? "zh-Hant" : "zh-Hans";
    }
    return codes.find((c) => c === t.split("-")[0]);
  }

  // Storage can be turned off; the menu still works without it.
  let saved = null;
  try { saved = localStorage.getItem(key); } catch {}

  const current = document.documentElement.lang;
  if (current === "en" && !location.search.includes("lang=en")) {
    const wanted = codes.includes(saved)
      ? saved
      : (navigator.languages || [navigator.language || "en"]).map(code).find(Boolean);
    if (wanted && wanted !== "en") {
      const page = location.pathname.match(/\/(support|privacy|delete-account)(?:\/|\/index\.html)?$/);
      // The home page's languages are in folders beside it.
      const path = page ? `../${wanted}/${page[1]}/` : `./${wanted}/`;
      location.replace(new URL(path, location.href.replace(/[?#].*$/, "")) + location.hash);
    }
  }

  addEventListener("DOMContentLoaded", () => {
    const menu = document.querySelector("select.language");
    if (!menu) return;
    const shown = menu.selectedIndex;
    menu.addEventListener("change", () => {
      const option = menu.selectedOptions[0];
      let address = option.value;
      try {
        localStorage.setItem(key, option.lang);
      } catch {
        // Without the choice saved, the English page would send the visitor straight back.
        if (option.lang === "en") address += "?lang=en";
      }
      location.href = address;
    });
    // Coming back to this page with the back button shows its own language again.
    addEventListener("pageshow", () => { menu.selectedIndex = shown; });
  });
})();
