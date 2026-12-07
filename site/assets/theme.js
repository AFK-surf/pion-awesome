// Runs before first paint: applies the saved theme choice and the resolved scheme.
(function () {
  var root = document.documentElement;
  var media = window.matchMedia("(prefers-color-scheme: dark)");
  var choice = "auto";
  try {
    choice = localStorage.getItem("pion-theme") || "auto";
  } catch (e) {}
  if (choice !== "light" && choice !== "dark") choice = "auto";

  function resolve() {
    var c = root.getAttribute("data-theme");
    root.setAttribute("data-resolved", c === "auto" ? (media.matches ? "dark" : "light") : c);
  }
  root.setAttribute("data-theme", choice);
  resolve();
  media.addEventListener("change", resolve);

  window.pionTheme = {
    get: function () { return root.getAttribute("data-theme"); },
    set: function (next) {
      root.setAttribute("data-theme", next);
      try {
        if (next === "auto") localStorage.removeItem("pion-theme");
        else localStorage.setItem("pion-theme", next);
      } catch (e) {}
      resolve();
    },
  };
})();
