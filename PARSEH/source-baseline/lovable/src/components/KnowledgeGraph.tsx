import { useEffect, useMemo, useRef } from "react";
import { select } from "d3-selection";
import { zoom, zoomIdentity, type D3ZoomEvent } from "d3-zoom";
import type { Concept, Relation } from "@/lib/types";
import { layoutGraph } from "@/lib/graph";

export function KnowledgeGraph({ concepts, relations, selected, path, onSelect }: { concepts: Concept[]; relations: Relation[]; selected?: string; path: string[]; onSelect: (id: string) => void }) {
  const svgRef = useRef<SVGSVGElement>(null);
  const zoomRef = useRef<ReturnType<typeof zoom<SVGSVGElement, unknown>> | null>(null);
  const nodes = useMemo(() => layoutGraph(concepts), [concepts]);
  const nodeMap = useMemo(() => new Map(nodes.map((node) => [node.concept.id, node])), [nodes]);
  const visibleIds = useMemo(() => new Set(concepts.map((item) => item.id)), [concepts]);
  const edges = relations.filter((relation) => visibleIds.has(relation.source) && visibleIds.has(relation.target));
  const pathEdges = new Set(path.slice(1).map((id, index) => [path[index], id].sort().join(":")));

  useEffect(() => {
    const svg = svgRef.current;
    if (!svg) return;
    const selection = select(svg);
    const zoomBehavior = zoom<SVGSVGElement, unknown>().scaleExtent([.35, 3.5]).on("zoom", (event: D3ZoomEvent<SVGSVGElement, unknown>) => {
      selection.select<SVGGElement>("g.graph-viewport").attr("transform", event.transform.toString());
    });
    zoomRef.current = zoomBehavior;
    selection.call(zoomBehavior).call(zoomBehavior.transform, zoomIdentity.translate(-65, 10).scale(.94));
    return () => { selection.on(".zoom", null); };
  }, []);

  const zoomBy = (factor: number) => { if (svgRef.current && zoomRef.current) select(svgRef.current).transition().duration(180).call(zoomRef.current.scaleBy, factor); };
  const reset = () => { if (svgRef.current && zoomRef.current) select(svgRef.current).transition().duration(180).call(zoomRef.current.transform, zoomIdentity.translate(-65, 10).scale(.94)); };

  return <div className="graph-surface">
    <svg ref={svgRef} className="graph-svg" role="img" aria-label="گراف تعاملی مفاهیم؛ برای بزرگ‌نمایی از چرخ ماوس و برای جابه‌جایی از کشیدن استفاده کنید">
      <g className="graph-viewport">
        {edges.map((relation) => { const from = nodeMap.get(relation.source); const to = nodeMap.get(relation.target); if (!from || !to) return null; const key = [from.concept.id, to.concept.id].sort().join(":"); const active = pathEdges.has(key); return <line key={relation.id} className={`graph-edge graph-edge-${relation.kind}`} x1={from.x} y1={from.y} x2={to.x} y2={to.y} style={active ? { stroke: "var(--cyan)", strokeWidth: 2.5, strokeOpacity: 1 } : undefined} />; })}
        {nodes.map((node) => { const isSelected = selected === node.concept.id; const inPath = path.includes(node.concept.id); return <g key={node.concept.id} className={`graph-node ${isSelected ? "graph-node-selected" : ""} ${path.length && !inPath ? "graph-node-dim" : ""}`} transform={`translate(${node.x},${node.y})`} role="button" tabIndex={0} aria-label={`انتخاب ${node.concept.label}`} aria-pressed={isSelected} onClick={() => onSelect(node.concept.id)} onKeyDown={(event) => { if (event.key === "Enter" || event.key === " ") { event.preventDefault(); onSelect(node.concept.id); } }}><title>{node.concept.label}: {node.concept.definition}</title><circle r={isSelected ? 10 : node.concept.featured ? 8 : 5} /><text y={isSelected ? -17 : -12}>{node.concept.label}</text></g>; })}
      </g>
    </svg>
    <div className="graph-controls"><button onClick={() => zoomBy(1.25)} aria-label="بزرگ‌نمایی">+</button><button onClick={() => zoomBy(.8)} aria-label="کوچک‌نمایی">−</button><button onClick={reset} aria-label="بازنشانی نمای گراف">↺</button></div>
    <div className="graph-legend">خط ممتد: پیوند · خط‌چین: تمایز · برنجی: استعاره / جریان</div>
  </div>;
}