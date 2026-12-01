(() => {
  const root = document.documentElement;
  root.classList.add("js");
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // header turns solid once the hero has scrolled away
  const head = document.querySelector("[data-head]");
  const hero = document.querySelector(".hero");
  if (head && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(([e]) => head.classList.toggle("is-solid", !e.isIntersecting), {
      rootMargin: "-80px 0px 0px 0px",
    }).observe(hero);
  } else if (head) {
    head.classList.add("is-solid");
  }

  // mobile menu
  const btn = document.querySelector("[data-menu-btn]");
  const menu = document.querySelector("[data-menu]");
  const setMenu = (open) => {
    if (!btn || !menu) return;
    btn.setAttribute("aria-expanded", String(open));
    menu.hidden = !open;
    head.classList.toggle("is-solid", open || window.scrollY > 40);
    document.body.style.overflow = open ? "hidden" : "";
    btn.querySelector("use").setAttribute("href", open ? "#i-x" : "#i-list");
  };
  btn?.addEventListener("click", () => setMenu(btn.getAttribute("aria-expanded") !== "true"));
  menu?.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });
  window.matchMedia("(min-width: 901px)").addEventListener("change", (m) => m.matches && setMenu(false));

  // reveal on scroll
  const items = document.querySelectorAll(".reveal");
  if (reduce || !("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("is-in"));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        const sibs = [...e.target.parentElement.children].filter((c) => c.classList.contains("reveal"));
        e.target.style.transitionDelay = `${Math.min(sibs.indexOf(e.target), 4) * 90}ms`;
        e.target.classList.add("is-in");
        io.unobserve(e.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    items.forEach((el) => io.observe(el));
  }

  // centrepiece rail buttons
  const track = document.querySelector("[data-rail-track]");
  document.querySelectorAll("[data-rail]").forEach((b) =>
    b.addEventListener("click", () => {
      const slide = track.querySelector(".slide");
      const step = slide ? slide.getBoundingClientRect().width + 20 : 320;
      track.scrollBy({ left: step * Number(b.dataset.rail), behavior: reduce ? "auto" : "smooth" });
    })
  );

  // lightbox, with next/previous inside the same collection
  const dlg = document.querySelector("[data-lightbox-dialog]");
  const lbImg = dlg?.querySelector("[data-lightbox-img]");
  const lbCap = dlg?.querySelector("[data-lightbox-cap]");
  const navBtns = dlg ? [...dlg.querySelectorAll("[data-lightbox-step]")] : [];
  const triggers = [...document.querySelectorAll("[data-lightbox]")];
  let group = [], at = 0;
  const show = (i) => {
    at = (i + group.length) % group.length;
    const t = group[at];
    lbImg.src = t.dataset.lightbox;
    lbImg.alt = t.querySelector("img")?.alt || "";
    lbCap.textContent = t.dataset.caption || "";
  };
  triggers.forEach((t) =>
    t.addEventListener("click", () => {
      if (!dlg?.showModal) return;
      group = t.dataset.group ? triggers.filter((x) => x.dataset.group === t.dataset.group) : [t];
      navBtns.forEach((b) => (b.hidden = group.length < 2));
      show(group.indexOf(t));
      dlg.showModal();
    })
  );
  navBtns.forEach((b) => b.addEventListener("click", () => show(at + Number(b.dataset.lightboxStep))));
  dlg?.addEventListener("keydown", (e) => {
    if (group.length < 2) return;
    if (e.key === "ArrowRight") show(at + 1);
    if (e.key === "ArrowLeft") show(at - 1);
  });
  let sx = null;
  dlg?.addEventListener("touchstart", (e) => (sx = e.touches[0].clientX), { passive: true });
  dlg?.addEventListener("touchend", (e) => {
    if (sx === null || group.length < 2) return;
    const dx = e.changedTouches[0].clientX - sx;
    if (Math.abs(dx) > 50) show(at + (dx < 0 ? 1 : -1));
    sx = null;
  });
  dlg?.querySelector("[data-lightbox-close]")?.addEventListener("click", () => dlg.close());
  dlg?.addEventListener("click", (e) => { if (e.target === dlg || e.target.tagName === "FIGURE") dlg.close(); });

  // enquiry form opens WhatsApp with the details filled in
  const form = document.querySelector("[data-form]");
  form?.addEventListener("submit", (e) => {
    e.preventDefault();
    const d = new FormData(form);
    const name = String(d.get("name") || "").trim();
    const nameField = form.querySelector("#f-name").closest(".field");
    nameField.classList.toggle("has-err", !name);
    form.querySelector("#f-name").setAttribute("aria-invalid", String(!name));
    form.querySelector("#f-name").setAttribute("aria-describedby", name ? "" : "e-name");
    if (!name) { form.querySelector("#f-name").focus(); return; }
    const date = d.get("date");
    const nice = date ? new Date(date + "T12:00").toLocaleDateString("en-ZA", { day: "numeric", month: "long", year: "numeric" }) : "";
    const lines = [
      `Hello Elegantly Yours, my name is ${name}.`,
      nice && `Date of my occasion: ${nice}`,
      `I would like: ${d.get("need")}`,
      d.get("colours") && `Colours: ${String(d.get("colours")).trim()}`,
      d.get("budget") && `Budget: ${String(d.get("budget")).trim()}`,
      d.get("message") && String(d.get("message")).trim(),
    ].filter(Boolean);
    window.open(`https://wa.me/27832726115?text=${encodeURIComponent(lines.join("\n"))}`, "_blank", "noopener");
  });

  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
