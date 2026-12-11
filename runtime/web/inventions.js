(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const state = { items: [], selected: null };
  const labels = {
    platform: "پلتفرم",
    product: "محصول",
    research_track: "مسیر تحقیق",
    experiment: "آزمایش"
  };
  const faStatus = {
    DISCOVERED: "کشف اولیه",
    RESEARCHED: "تحقیق‌شده",
    PROPOSED: "پیشنهادی",
    IMPLEMENTED: "پیاده‌سازی‌شده",
    EXPERIMENTED: "آزمایش‌شده",
    VALIDATED: "اعتبارسنجی‌شده",
    BLOCKED: "مسدود",
    NOT_RUN: "اجرا نشده",
    SUPERSEDED: "جایگزین‌شده"
  };

  function esc(value) {
    return String(value ?? "").replace(/[&<>"']/g, (char) => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;"
    }[char]));
  }

  function filtered() {
    const query = $("query").value.trim().toLowerCase();
    const kind = $("kind-filter").value;
    const status = $("status-filter").value;
    return state.items.filter((item) => {
      const matchesKind = !kind || item.kind === kind;
      const matchesStatus = !status || item.status === status;
      const haystack = [item.id, item.title, item.summary, item.hypothesis]
        .join(" ").toLowerCase();
      return matchesKind && matchesStatus && (!query || haystack.includes(query));
    });
  }

  function render() {
    const items = filtered();
    $("result-count").textContent = items.length + " مورد";

    if (!items.length) {
      $("product-grid").innerHTML = '<p class="empty">موردی با این فیلتر پیدا نشد.</p>';
    } else {
      $("product-grid").innerHTML = items.map((item) => {
        const pressed = state.selected === item.id ? "true" : "false";
        return [
          '<button class="product" type="button" data-id="', esc(item.id),
          '" aria-pressed="', pressed, '">',
          '<div class="product-top"><span class="product-id">', esc(item.id),
          '</span><span class="pill">', esc(labels[item.kind] || item.kind),
          '</span></div><h3>', esc(item.title), '</h3><p>', esc(item.summary),
          '</p><div class="product-foot"><span>', esc(faStatus[item.status] || item.status),
          '</span><span class="status">', esc(item.evidence_state),
          '</span></div></button>'
        ].join("");
      }).join("");
    }

    document.querySelectorAll(".product").forEach((button) => {
      button.addEventListener("click", () => select(button.dataset.id));
    });
  }

  function select(id) {
    const item = state.items.find((candidate) => candidate.id === id);
    if (!item) return;
    state.selected = id;
    render();

    const risks = (item.risks || [])
      .map((risk) => "<li>" + esc(risk) + "</li>")
      .join("") || "<li>ثبت نشده</li>";
    const sources = (item.source_urls || [])
      .map((url) => '<a href="' + esc(url) + '" target="_blank" rel="noopener noreferrer">' +
        esc(url) + "</a>")
      .join("") || "<p>منبعی ثبت نشده است.</p>";

    $("detail").innerHTML = [
      '<p class="eyebrow">PRODUCT BRIEF · ', esc(item.id), "</p>",
      "<h2>", esc(item.title), "</h2><p>", esc(item.summary), "</p>",
      "<dl>",
      "<div><dt>فرضیه</dt><dd>", esc(item.hypothesis || "هنوز تعریف نشده"), "</dd></div>",
      "<div><dt>اولین خروجی</dt><dd>", esc(item.first_deliverable || "تعریف نشده"), "</dd></div>",
      "<div><dt>وضعیت شواهد</dt><dd>", esc(item.evidence_state), "</dd></div>",
      "<div><dt>وضعیت مجوز</dt><dd>", esc(item.license_state), "</dd></div>",
      "</dl><b>ریسک‌ها</b><ul>", risks, "</ul>",
      "<b>منابع اولیه</b>", sources,
      '<p class="footnote">وضعیت محصول و شواهد مستقل نگهداری می‌شوند؛ این رکورد اثبات‌کننده عملکرد نیست.</p>'
    ].join("");
  }

  async function boot() {
    try {
      const response = await fetch("/api/v1/inventions/catalog", {
        headers: { Accept: "application/json" }
      });
      if (!response.ok) throw new Error("HTTP " + response.status);
      const data = await response.json();
      state.items = data.records || [];
      $("total-count").textContent = state.items.length;
      $("active-count").textContent = state.items.filter((item) =>
        ["PROPOSED", "IMPLEMENTED", "EXPERIMENTED"].includes(item.status)
      ).length;
      $("research-count").textContent = state.items.filter((item) =>
        item.kind === "research_track"
      ).length;
      $("catalog-state").textContent = "متصل";
      render();
    } catch (error) {
      $("catalog-state").textContent = "خطا";
      $("product-grid").innerHTML =
        '<p class="empty">کاتالوگ در دسترس نیست. ' + esc(error.message) + "</p>";
    }
  }

  ["query", "kind-filter", "status-filter"].forEach((id) => {
    $(id).addEventListener(id === "query" ? "input" : "change", render);
  });
  boot();
})();