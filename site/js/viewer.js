// Full-screen drawing viewer. Each figure is a normal link to the full image,
// so without JavaScript the drawing still opens on its own.
(() => {
  const links = [...document.querySelectorAll("a[data-fig]")];
  if (!links.length || typeof HTMLDialogElement !== "function") return;

  const dlg = document.getElementById("viewer");
  const img = dlg.querySelector(".stage img");
  const stage = dlg.querySelector(".stage");
  const cap = dlg.querySelector(".cap");
  const count = dlg.querySelector(".count");
  const zoomBtn = dlg.querySelector("[data-act=zoom]");
  let i = 0, opener = null;

  function setZoom(on) {
    stage.classList.toggle("zoomed", on);
    zoomBtn.textContent = on ? "Fit" : "Zoom";
    zoomBtn.setAttribute("aria-pressed", String(on));
  }

  function show(n) {
    i = (n + links.length) % links.length;
    const a = links[i];
    setZoom(false);
    img.classList.toggle("photo", a.classList.contains("photo"));
    img.removeAttribute("src");
    img.alt = a.dataset.alt || "";
    img.src = a.href;
    cap.textContent = a.dataset.cap || "";
    count.textContent = `${i + 1} / ${links.length}`;
    history.replaceState(null, "", `#fig-${i + 1}`);
    // warm the neighbours
    [i + 1, i - 1].forEach(k => { const l = links[(k + links.length) % links.length]; new Image().src = l.href; });
  }

  links.forEach((a, n) => a.addEventListener("click", e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    open(n, a);
  }));

  function open(n, from) {
    opener = from || links[n];
    show(n);
    dlg.showModal();
    document.documentElement.style.overflow = "hidden";
  }

  dlg.addEventListener("close", () => {
    document.documentElement.style.overflow = "";
    history.replaceState(null, "", location.pathname + location.search);
    img.removeAttribute("src");
    if (opener) opener.focus();
  });

  dlg.addEventListener("click", e => {
    const act = e.target.closest("[data-act]")?.dataset.act;
    if (act === "close") dlg.close();
    else if (act === "next") show(i + 1);
    else if (act === "prev") show(i - 1);
    else if (act === "zoom") setZoom(!stage.classList.contains("zoomed"));
    else if (e.target === img) {
      const zoom = !stage.classList.contains("zoomed");
      const r = img.getBoundingClientRect();
      const fx = (e.clientX - r.left) / r.width, fy = (e.clientY - r.top) / r.height;
      setZoom(zoom);
      if (zoom) {
        stage.scrollLeft = fx * img.scrollWidth - stage.clientWidth / 2;
        stage.scrollTop = fy * img.scrollHeight - stage.clientHeight / 2;
      }
    } else if (e.target === stage) dlg.close();
  });

  dlg.addEventListener("keydown", e => {
    if (e.key === "ArrowRight") { e.preventDefault(); show(i + 1); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); show(i - 1); }
  });

  // deep link: page.html#fig-3 opens the third drawing
  const m = location.hash.match(/^#fig-(\d+)$/);
  if (m && links[m[1] - 1]) open(m[1] - 1);

  // swipe between drawings on touch screens (only when not zoomed)
  let sx = null, sy = 0;
  stage.addEventListener("touchstart", e => {
    if (e.touches.length === 1 && !stage.classList.contains("zoomed")) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }
    else sx = null;
  }, { passive: true });
  stage.addEventListener("touchend", e => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) show(i + (dx < 0 ? 1 : -1));
    sx = null;
  });
})();
