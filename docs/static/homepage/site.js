/* Site behaviour: theme switch, copy buttons, table of contents, scroll frames,
   figure animations.
   The theme itself is applied by a tiny inline script in <head> (no flash on load);
   everything here is progressive enhancement. */
(function () {
  "use strict";

  var root = document.documentElement;
  var STORAGE_KEY = "theme";
  var THEME_COLORS = { light: "#f6f7fb", dark: "#080c18" };
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var systemLight = window.matchMedia("(prefers-color-scheme: light)");

  function onChange(query, handler) {
    if (query.addEventListener) query.addEventListener("change", handler);
    else if (query.addListener) query.addListener(handler);
  }

  /* Theme ------------------------------------------------------------------ */

  function currentTheme() {
    return root.getAttribute("data-theme") === "light" ? "light" : "dark";
  }

  function storedTheme() {
    try {
      var value = localStorage.getItem(STORAGE_KEY);
      return value === "light" || value === "dark" ? value : null;
    } catch (error) {
      return null;
    }
  }

  function syncThemeControls() {
    var theme = currentTheme();
    var label = "Switch to " + (theme === "light" ? "dark" : "light") + " theme";
    document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
      button.setAttribute("aria-label", label);
      button.setAttribute("title", label);
    });
    var themeColor = document.querySelector('meta[name="theme-color"]');
    if (themeColor) themeColor.setAttribute("content", THEME_COLORS[theme]);
  }

  function setTheme(theme, persist) {
    root.setAttribute("data-theme", theme);
    if (persist) {
      try {
        localStorage.setItem(STORAGE_KEY, theme);
      } catch (error) {
        /* private mode: the choice simply lasts for this page view */
      }
    }
    syncThemeControls();
  }

  document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
    button.addEventListener("click", function () {
      var next = currentTheme() === "light" ? "dark" : "light";
      if (document.startViewTransition && !reduceMotion.matches) {
        document.startViewTransition(function () {
          setTheme(next, true);
        });
      } else {
        setTheme(next, true);
      }
    });
  });

  // With data-default-theme="system", follow the OS until the visitor picks a theme.
  onChange(systemLight, function (event) {
    if (root.getAttribute("data-default-theme") === "system" && !storedTheme()) {
      setTheme(event.matches ? "light" : "dark", false);
    }
  });

  // Keep several open tabs in step.
  window.addEventListener("storage", function (event) {
    if (event.key === STORAGE_KEY && (event.newValue === "light" || event.newValue === "dark")) {
      setTheme(event.newValue, false);
    }
  });

  syncThemeControls();

  /* Copy buttons ------------------------------------------------------------- */

  function legacyCopy(text) {
    var textarea = document.createElement("textarea");
    textarea.value = text;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "fixed";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.select();
    var copied = false;
    try {
      copied = document.execCommand("copy");
    } catch (error) {
      copied = false;
    }
    document.body.removeChild(textarea);
    return copied;
  }

  function copyText(text) {
    var fallback = function () {
      return legacyCopy(text) ? Promise.resolve() : Promise.reject(new Error("copy failed"));
    };
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).catch(fallback);
    }
    return fallback();
  }

  // Last resort when the browser refuses clipboard access: select the text for a manual copy.
  function selectContents(element) {
    var selection = window.getSelection && window.getSelection();
    if (!selection) return false;
    var range = document.createRange();
    range.selectNodeContents(element);
    selection.removeAllRanges();
    selection.addRange(range);
    return true;
  }

  document.querySelectorAll("[data-copy-target]").forEach(function (button) {
    var label = button.querySelector("[data-copy-label]");
    var defaultText = label ? label.textContent : "";
    var defaultAria = button.getAttribute("aria-label") || "";
    var timer = null;

    function flash(text, copied) {
      button.classList.toggle("is-copied", copied);
      if (label) label.textContent = text;
      button.setAttribute("aria-label", text);
      window.clearTimeout(timer);
      timer = window.setTimeout(function () {
        button.classList.remove("is-copied");
        if (label) label.textContent = defaultText;
        button.setAttribute("aria-label", defaultAria);
      }, 1800);
    }

    button.addEventListener("click", function () {
      var target = document.getElementById(button.getAttribute("data-copy-target"));
      if (!target) return;
      copyText(target.textContent.trim()).then(
        function () {
          flash("Copied", true);
        },
        function () {
          var shortcut = /Mac|iPhone|iPad/.test(navigator.platform || "") ? "\u2318C" : "Ctrl+C";
          flash(selectContents(target) ? "Press " + shortcut : "Copy failed", false);
        }
      );
    });
  });

  /* Table of contents: highlight the section being read ------------------------ */

  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('[data-toc] a[href^="#"]'));
  if (tocLinks.length) {
    var linksById = {};
    tocLinks.forEach(function (link) {
      var id = decodeURIComponent(link.getAttribute("href").slice(1));
      (linksById[id] = linksById[id] || []).push(link);
    });

    var headings = Object.keys(linksById)
      .map(function (id) {
        return document.getElementById(id);
      })
      .filter(Boolean)
      .sort(function (a, b) {
        return a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1;
      });

    var activeId = null;

    var activate = function (id) {
      if (id === activeId) return;
      activeId = id;
      tocLinks.forEach(function (link) {
        link.removeAttribute("aria-current");
        link.classList.remove("is-parent");
      });
      (linksById[id] || []).forEach(function (link) {
        link.setAttribute("aria-current", "location");
        var item = link.closest("li");
        var parentItem = item && item.parentElement ? item.parentElement.closest("li") : null;
        var parentLink = parentItem ? parentItem.querySelector("a") : null;
        if (parentLink) parentLink.classList.add("is-parent");
        var rail = link.closest("[data-toc-rail]");
        if (rail && rail.scrollHeight > rail.clientHeight) {
          var top = link.offsetTop - rail.clientHeight / 2;
          rail.scrollTop = Math.max(0, top);
        }
      });
    };

    var ticking = false;
    var updateActive = function () {
      ticking = false;
      var line = Math.min(window.innerHeight * 0.3, 260);
      var current = null;
      for (var i = 0; i < headings.length; i += 1) {
        if (headings[i].getBoundingClientRect().top <= line) current = headings[i].id;
        else break;
      }
      activate(current);
    };

    window.addEventListener(
      "scroll",
      function () {
        if (!ticking) {
          ticking = true;
          window.requestAnimationFrame(updateActive);
        }
      },
      { passive: true }
    );
    window.addEventListener("resize", updateActive);
    updateActive();

    // The collapsible table of contents closes once a link is chosen.
    document.querySelectorAll("details[data-toc]").forEach(function (details) {
      details.addEventListener("click", function (event) {
        if (event.target.closest && event.target.closest("a")) details.removeAttribute("open");
      });
    });
  }

  /* Scroll frames: wide diagrams scroll sideways; keyboard-reachable while they do */

  var frames = Array.prototype.slice.call(document.querySelectorAll("[data-scroll-frame]"));
  if (frames.length) {
    var syncFrames = function () {
      frames.forEach(function (frame) {
        if (frame.scrollWidth > frame.clientWidth + 1) frame.setAttribute("tabindex", "0");
        else frame.removeAttribute("tabindex");
      });
    };
    syncFrames();
    window.addEventListener("resize", syncFrames);
    window.addEventListener("load", syncFrames);
  }

  /* Figure animations: only run while visible, never with reduced motion -------- */

  var figures = Array.prototype.slice.call(document.querySelectorAll("[data-animated]"));
  if (figures.length) {
    var visible = new WeakMap();

    var apply = function (figure) {
      var playing = !reduceMotion.matches && visible.get(figure) !== false;
      figure.classList.toggle("is-paused", !playing);
      figure.querySelectorAll("svg").forEach(function (svg) {
        if (typeof svg.pauseAnimations !== "function") return;
        if (playing) svg.unpauseAnimations();
        else svg.pauseAnimations();
      });
    };

    if ("IntersectionObserver" in window) {
      var observer = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            visible.set(entry.target, entry.isIntersecting);
            apply(entry.target);
          });
        },
        { rootMargin: "160px 0px" }
      );
      figures.forEach(function (figure) {
        observer.observe(figure);
      });
    } else {
      figures.forEach(apply);
    }

    onChange(reduceMotion, function () {
      figures.forEach(apply);
    });
  }
})();
