import type { Concept, Relation } from "./types";

export interface GraphNode {
  concept: Concept;
  x: number;
  y: number;
}

export function layoutGraph(concepts: Concept[]): GraphNode[] {
  const domainOrder = ["language", "philosophy", "mathematics", "computing", "systems", "design", "cognition", "history"];
  const columns = new Map(domainOrder.map((id, index) => [id, { x: 130 + (index % 4) * 240, y: 90 + Math.floor(index / 4) * 330 }]));
  const counters = new Map<string, number>();
  return concepts.map((concept) => {
    const center = columns.get(concept.domain) ?? { x: 500, y: 300 };
    const index = counters.get(concept.domain) ?? 0;
    counters.set(concept.domain, index + 1);
    const angle = index * 2.39996;
    const radius = index === 0 ? 0 : 48 + Math.sqrt(index) * 31;
    return { concept, x: center.x + Math.cos(angle) * radius, y: center.y + Math.sin(angle) * radius * .72 };
  });
}

export function findPath(start: string, end: string, relations: Relation[]): string[] {
  if (start === end) return [start];
  const queue = [start];
  const previous = new Map<string, string>();
  const seen = new Set([start]);
  while (queue.length) {
    const current = queue.shift()!;
    const neighbors = relations.flatMap((relation) => relation.source === current ? [relation.target] : relation.target === current ? [relation.source] : []);
    for (const neighbor of neighbors) {
      if (seen.has(neighbor)) continue;
      seen.add(neighbor); previous.set(neighbor, current);
      if (neighbor === end) {
        const path = [end];
        let cursor = end;
        while (previous.has(cursor)) { cursor = previous.get(cursor)!; path.unshift(cursor); }
        return path;
      }
      queue.push(neighbor);
    }
  }
  return [];
}