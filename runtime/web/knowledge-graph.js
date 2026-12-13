(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const state = { graph: null, selected: null };
  const svgNS = "http://www.w3.org/2000/svg";
  const numberFa = (value) => new Intl.NumberFormat("fa-IR").format(value || 0);
  const setText = (id, value) => { $(id).textContent = String(value); };
  const element = (tag, className, value) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (value !== undefined) node.textContent = value;
    return node;
  };
  const svgElement = (tag, attrs = {}) => {
    const node = document.createElementNS(svgNS, tag);
    for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
    return node;
  };
  const relationLabel = (edge) => edge.predicate.replaceAll("_", " ");
  function setStatus(message, error = false) {
    const node = $("load-status");
    node.textContent = message;
    node.classList.toggle("error", error);
  }
  async function loadGraph() {
    setStatus("در حال دریافت گراف از Runtime…");
    $("refresh").disabled = true;
    try {
      const response = await fetch("/api/v1/graph", { headers: { Accept: "application/json" } });
      if (!response.ok) throw new Error("HTTP " + response.status);
      const data = await response.json();
      if (!Array.isArray(data.nodes) || !Array.isArray(data.edges)) throw new Error("ساختار پاسخ گراف معتبر نیست");
      state.graph = data;
      const predicates = [...new Set(data.edges.map((edge) => edge.predicate).filter(Boolean))].sort();
      const select = $("predicate");
      while (select.options.length > 1) select.remove(1);
      for (const predicate of predicates) {
        const option = element("option", "", predicate);
        option.value = predicate;
        select.append(option);
      }
      const summary = data.summary || {};
      setText("total-nodes", numberFa(summary.node_count ?? data.nodes.length));
      setText("total-edges", numberFa(summary.edge_count ?? data.edges.length));
      setText("resolved-edges", numberFa(summary.resolved_edge_count));
      setText("unresolved-edges", numberFa(summary.unresolved_edge_count));
      setStatus("گراف بارگذاری شد · نسخه طرحواره " + (data.schema_version ?? "نامشخص"));
      render();
    } catch (error) {
      setStatus("بارگذاری ناموفق: " + error.message, true);
      $("graph-stage").replaceChildren(element("div", "empty", "داده گراف در دسترس نیست."));
    } finally {
      $("refresh").disabled = false;
    }
  }
  function selectedFilters() {
    return {
      query: $("query").value.trim().toLocaleLowerCase(),
      predicate: $("predicate").value,
      direction: $("direction").value,
      status: $("edge-status").value,
      depth: Number($("depth").value)
    };
  }
  function filterEdges(filters) {
    return state.graph.edges.filter((edge) =>
      (!filters.predicate || edge.predicate === filters.predicate) &&
      (!filters.status || edge.status === filters.status)
    );
  }
  function neighborhood(seed, edges, direction, depth) {
    if (!seed) return null;
    const visited = new Set([seed]);
    let frontier = new Set([seed]);
    for (let level = 0; level < depth; level += 1) {
      const next = new Set();
      for (const edge of edges) {
        if (direction !== "incoming" && frontier.has(edge.source) && edge.target) next.add(edge.target);
        if (direction !== "outgoing" && edge.target && frontier.has(edge.target)) next.add(edge.source);
      }
      const unseen = [...next].filter((id) => !visited.has(id));
      for (const id of unseen) visited.add(id);
      frontier = new Set(unseen);
      if (!frontier.size) break;
    }
    return visited;
  }
  function render() {
    if (!state.graph) return;
    const filters = selectedFilters();
    const nodes = state.graph.nodes;
    const nodeById = new Map(nodes.map((node) => [node.id, node]));
    const allFilteredEdges = filterEdges(filters);
    let focus = state.selected;
    if (filters.query) {
      const match = nodes.find((node) =>
        [node.id, node.label, ...(node.domains || []), ...(node.layers || [])]
          .join(" ").toLocaleLowerCase().includes(filters.query)
      );
      focus = match ? match.id : null;
    }
    if (filters.query && !focus) {
      $("graph-stage").replaceChildren(element("div", "empty", "گره منطبق پیدا نشد."));
      setText("visible-count", "۰ گره · ۰ یال");
      setText("graph-caption", "نتیجه‌ای برای نمایش وجود ندارد");
      $("node-details").replaceChildren(element("div", "empty", "گره منطبق پیدا نشد."));
      return;
    }
    const allowed = neighborhood(focus, allFilteredEdges, filters.direction, filters.depth);
    let visibleNodes = nodes.filter((node) => {
      if (allowed && !allowed.has(node.id)) return false;
      if (filters.query && ![node.id, node.label, ...(node.domains || []), ...(node.layers || [])].join(" ").toLocaleLowerCase().includes(filters.query) && !allowed) return false;
      return true;
    });
    if (filters.query && focus && allowed) visibleNodes = nodes.filter((node) => allowed.has(node.id));
    const visibleIds = new Set(visibleNodes.map((node) => node.id));
    const visibleEdges = allFilteredEdges.filter((edge) => visibleIds.has(edge.source) && edge.target && visibleIds.has(edge.target));
    $("graph-stage").replaceChildren();
    if (!visibleNodes.length) {
      $("graph-stage").append(element("div", "empty", "گره‌ای با این فیلترها پیدا نشد."));
      setText("visible-count", "۰ گره · ۰ یال");
      setText("graph-caption", "نتیجه‌ای برای نمایش وجود ندارد");
      return;
    }
    const width = 1000, height = 650, centerX = width / 2, centerY = height / 2;
    const positions = new Map();
    const ordered = [...visibleNodes].sort((a, b) => a.id.localeCompare(b.id));
    const radius = Math.min(250, 90 + ordered.length * 5);
    ordered.forEach((node, index) => {
      const angle = (index / ordered.length) * Math.PI * 2 - Math.PI / 2;
      positions.set(node.id, { x: centerX + Math.cos(angle) * radius, y: centerY + Math.sin(angle) * radius });
    });
    for (let iteration = 0; iteration < 55; iteration += 1) {
      const forces = new Map(ordered.map((node) => [node.id, { x: 0, y: 0 }]));
      for (let i = 0; i < ordered.length; i += 1) for (let j = i + 1; j < ordered.length; j += 1) {
        const a = positions.get(ordered[i].id), b = positions.get(ordered[j].id);
        let dx = a.x - b.x, dy = a.y - b.y;
        const distance2 = Math.max(dx * dx + dy * dy, 100);
        const force = Math.min(5000 / distance2, 1.8);
        const distance = Math.sqrt(distance2);
        dx = dx / distance * force; dy = dy / distance * force;
        forces.get(ordered[i].id).x += dx; forces.get(ordered[i].id).y += dy;
        forces.get(ordered[j].id).x -= dx; forces.get(ordered[j].id).y -= dy;
      }
      for (const edge of visibleEdges) {
        const a = positions.get(edge.source), b = positions.get(edge.target);
        if (!a || !b) continue;
        const dx = b.x - a.x, dy = b.y - a.y, distance = Math.max(Math.hypot(dx, dy), 1);
        const force = (distance - 145) * 0.0015;
        forces.get(edge.source).x += dx / distance * force;
        forces.get(edge.source).y += dy / distance * force;
        forces.get(edge.target).x -= dx / distance * force;
        forces.get(edge.target).y -= dy / distance * force;
      }
      for (const node of ordered) {
        const p = positions.get(node.id), f = forces.get(node.id);
        p.x = Math.max(65, Math.min(width - 65, p.x + f.x));
        p.y = Math.max(55, Math.min(height - 55, p.y + f.y));
      }
    }
    const svg = svgElement("svg", { viewBox: "0 0 1000 650", role: "img", "aria-label": "گراف روابط مفاهیم EKTA" });
    const defs = svgElement("defs");
    const marker = svgElement("marker", { id: "arrow", viewBox: "0 0 10 10", refX: "8", refY: "5", markerWidth: "5", markerHeight: "5", orient: "auto-start-reverse" });
    marker.append(svgElement("path", { d: "M 0 0 L 10 5 L 0 10 z", fill: "#8293a3" }));
    defs.append(marker); svg.append(defs);
    const edgeLayer = svgElement("g"), nodeLayer = svgElement("g");
    for (const edge of visibleEdges) {
      const a = positions.get(edge.source), b = positions.get(edge.target);
      const line = svgElement("line", { x1: a.x, y1: a.y, x2: b.x, y2: b.y, class: "edge" + (edge.status === "resolved" ? "" : " unresolved") });
      const title = svgElement("title");
      title.textContent = edge.predicate + " · " + edge.status;
      line.append(title);
      edgeLayer.append(line);
      if (visibleEdges.length < 45) {
        const label = svgElement("text", { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 - 5, class: "edge-label" });
        label.textContent = relationLabel(edge); edgeLayer.append(label);
      }
    }
    for (const node of visibleNodes) {
      const p = positions.get(node.id);
      const group = svgElement("g", { class: "node" + (node.id === focus ? " selected" : ""), tabindex: "0", role: "button", "aria-label": node.label });
      group.append(svgElement("circle", { cx: p.x, cy: p.y, r: node.id === focus ? 13 : 9 }));
      const label = svgElement("text", { x: p.x, y: p.y + 27 });
      label.textContent = node.label.length > 24 ? node.label.slice(0, 22) + "…" : node.label;
      group.append(label);
      group.addEventListener("click", () => selectNode(node.id));
      group.addEventListener("keydown", (event) => { if (event.key === "Enter" || event.key === " ") { event.preventDefault(); selectNode(node.id); } });
      nodeLayer.append(group);
    }
    svg.append(edgeLayer, nodeLayer);
    $("graph-stage").append(svg);
    setText("visible-count", numberFa(visibleNodes.length) + " گره · " + numberFa(visibleEdges.length) + " یال");
    setText("graph-caption", focus ? "نمای همسایگی: " + (nodeById.get(focus)?.label || focus) : "نمای کلی گراف · " + numberFa(nodes.length) + " مفهوم");
    if (focus && nodeById.has(focus)) showDetails(nodeById.get(focus), state.graph.edges);
    else $("node-details").replaceChildren(element("div", "empty", "برای مشاهده شناسنامه و روابط، یک گره را انتخاب کن."));
  }
  function selectNode(id) { state.selected = id; render(); }
  function showDetails(node, edges) {
    const root = $("node-details");
    root.replaceChildren();
    root.append(element("div", "detail-name", node.label));
    root.append(element("div", "detail-id", node.id));
    root.append(element("div", "detail-meta", "وضعیت: " + (node.status || "نامشخص") + " · نسخه: " + (node.revision || "نامشخص")));
    const link = element("a", "detail-link", "بازکردن شناسنامه مفهوم ↗");
    link.href = "/api/v1/concepts/" + encodeURIComponent(node.id); link.target = "_blank"; link.rel = "noopener";
    root.append(link);
    const domains = element("div", "detail-meta", "حوزه‌ها: " + ((node.domains || []).join("، ") || "ثبت نشده"));
    root.append(domains);
    for (const [title, matches] of [
      ["روابط خروجی", edges.filter((edge) => edge.source === node.id)],
      ["روابط ورودی", edges.filter((edge) => edge.target === node.id)]
    ]) {
      const group = element("section", "relation-group");
      group.append(element("h3", "", title + " · " + numberFa(matches.length)));
      for (const edge of matches.slice(0, 30)) {
        const item = element("div", "relation-item");
        const source = state.graph.nodes.find((candidate) => candidate.id === edge.source);
        const target = state.graph.nodes.find((candidate) => candidate.id === edge.target);
        const sourceLabel = source?.label || edge.source;
        const targetLabel = target?.label || edge.target_label || "هدف نامشخص";
        item.append(element("b", "", sourceLabel + " —[" + relationLabel(edge) + "]→ " + targetLabel));
        item.append(element("small", "", (edge.source || "UNKNOWN") + " → " + (edge.target || edge.target_label || "UNRESOLVED")));
        if (edge.status !== "resolved") item.append(element("span", "relation-status", " · " + edge.status));
        group.append(item);
      }
      if (!matches.length) group.append(element("div", "detail-meta", "رابطه‌ای ثبت نشده است."));
      root.append(group);
    }
  }
  $("query").addEventListener("input", render);
  $("predicate").addEventListener("change", render);
  $("direction").addEventListener("change", render);
  $("edge-status").addEventListener("change", render);
  $("depth").addEventListener("input", () => { setText("depth-value", numberFa($("depth").value)); render(); });
  $("clear-focus").addEventListener("click", () => { state.selected = null; $("query").value = ""; render(); });
  $("refresh").addEventListener("click", loadGraph);
  loadGraph();
})();
