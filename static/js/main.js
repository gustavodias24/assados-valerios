(() => {
  const header = document.querySelector("[data-header]");
  const menuButton = document.querySelector("[data-menu-toggle]");
  const nav = document.querySelector("[data-nav]");

  const updateHeader = () => {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 20);
  };

  const closeMenu = () => {
    if (!menuButton || !nav) return;
    menuButton.setAttribute("aria-expanded", "false");
    nav.classList.remove("is-open");
    document.body.classList.remove("menu-open");
  };

  const openMenu = () => {
    if (!menuButton || !nav) return;
    menuButton.setAttribute("aria-expanded", "true");
    nav.classList.add("is-open");
    document.body.classList.add("menu-open");
  };

  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });

  if (menuButton && nav) {
    menuButton.addEventListener("click", () => {
      const isOpen = menuButton.getAttribute("aria-expanded") === "true";
      isOpen ? closeMenu() : openMenu();
    });

    nav.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
    window.addEventListener("resize", () => {
      if (window.innerWidth > 860) closeMenu();
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        closeMenu();
        menuButton.focus();
      }
    });
  }

  const revealElements = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -8%", threshold: 0.08 }
    );

    revealElements.forEach((element, index) => {
      if (!element.classList.contains("is-visible")) {
        element.style.transitionDelay = `${Math.min(index % 4, 3) * 55}ms`;
        revealObserver.observe(element);
      }
    });
  } else {
    revealElements.forEach((element) => element.classList.add("is-visible"));
  }

  const categoryBar = document.querySelector("[data-category-bar]");
  const menuGroups = document.querySelectorAll("[data-menu-group]");

  if (categoryBar && menuGroups.length) {
    const categoryLinks = categoryBar.querySelectorAll("[data-category]");

    const showCategory = (category) => {
      menuGroups.forEach((group) => {
        const shouldShow = category === "todos" || group.dataset.menuGroup === category;
        group.hidden = !shouldShow;
      });

      categoryLinks.forEach((link) => {
        const isActive = link.dataset.category === category;
        link.classList.toggle("is-active", isActive);
        if (isActive) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      });
    };

    categoryLinks.forEach((link) => {
      link.addEventListener("click", (event) => {
        event.preventDefault();
        const category = link.dataset.category || "todos";
        showCategory(category);
        history.replaceState(null, "", `#${category}`);
        const targetTop = document.querySelector(".menu-page").getBoundingClientRect().top + window.scrollY - 130;
        window.scrollTo({ top: targetTop, behavior: "smooth" });
      });
    });

    const hash = window.location.hash.replace("#", "");
    const categoryFromHash = Array.from(categoryLinks).some((link) => link.dataset.category === hash);
    if (categoryFromHash) showCategory(hash);
  }
})();
