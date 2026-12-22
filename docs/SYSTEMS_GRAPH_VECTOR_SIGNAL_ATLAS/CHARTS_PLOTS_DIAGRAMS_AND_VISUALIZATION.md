# Charts, Plots, Diagrams and Visualization Taxonomy

## 1. Semantic distinctions

- **Chart/plot:** encodes data, a statistical summary or a mathematical model.
- **Diagram:** explains structure, process, architecture or relation; may not be quantitative.
- **Graph (visualization):** ambiguous term; may mean a mathematical graph or a plotted curve. Always qualify it.
- **Graph drawing:** visual embedding of a mathematical graph.
- **Scientific visualization:** maps simulation/measurement data, often spatial or multidimensional, to visual representations.
- **Information visualization:** supports exploration and reasoning over abstract/non-spatial data.

## 2. Quantitative chart families

| Analytical task | Suitable families |
|---|---|
| Comparison/ranking | Bar, dot, lollipop, dumbbell, slope |
| Time evolution | Line, step, area, event raster, sparklines |
| Distribution | Histogram, density, ECDF, box, violin, beeswarm |
| Relationship | Scatter, bubble, hexbin, correlation matrix |
| Part-to-whole | Stacked bar, mosaic, treemap; pie/donut only for few clear categories |
| Flow | Sankey, alluvial, chord, flow map |
| Hierarchy | Tree map, dendrogram, icicle, sunburst |
| Geospatial | Point map, choropleth, cartogram, flow map |
| Multivariate | Parallel coordinates, radar (limited), small multiples |
| Uncertainty | Error bars, confidence/prediction bands, fan/cone, interval plots |
| Reliability | Survival curve, hazard plot, control chart |
| Process | Gantt, swimlane, state-transition and sequence diagrams |
| Frequency/spectrum | FFT magnitude/phase, PSD, spectrogram, waterfall |
| Scientific field | Contour, heatmap, vector field, streamline, isosurface, volume rendering |

## 3. Structural and engineering diagrams

Block diagrams, system context, architecture, component, deployment, circuit/schematic, wiring, ladder logic, state machine, finite-state, sequence, activity, data-flow, control-flow, signal-flow, piping/instrumentation, timing, waveform, Bode, Nyquist, Nichols, Smith chart, Sankey, network topology and fault-tree diagrams.

## 4. Chart selection procedure

1. Identify the question: compare, rank, trend, distribution, relation, composition, flow, spatial field, uncertainty or mechanism.
2. Identify variable types: nominal, ordinal, interval, ratio, temporal, spatial, categorical, count or vector-valued.
3. Identify sampling and aggregation: raw observations, summary statistics, model outputs or inferred estimates.
4. Select visual channels: position, length, angle, area, color, shape, orientation, texture and motion.
5. State axes, units, scales, baseline, binning, transformations and missing-data behavior.
6. Show uncertainty where relevant and explain whether bars denote SD, SEM, confidence or prediction intervals.
7. Test legibility, color accessibility, monochrome reproduction and small-screen behavior.
8. Check for misleading truncation, dual axes, 3D perspective distortion, overplotting and hidden aggregation.

## 5. Visual encoding invariants

- Position and length generally support more precise comparisons than angle/area.
- Do not use color as the only carrier of category or status.
- Avoid 3D decoration for quantitative comparison.
- A logarithmic scale must be labeled and justified.
- A dual-axis chart must disclose independent scales and avoid implying direct equivalence.
- A line should not imply continuity for unordered categories.
- A chart must preserve units and data lineage.
- Generated layouts do not become canonical knowledge.

## 6. Diagramming and rendering tools

Graphviz/DOT, Mermaid, PlantUML, D2, diagrams.net, Cytoscape, Gephi, Vega-Lite, Observable Plot, Matplotlib, Plotly, Bokeh and scientific visualization stacks such as ParaView/VTK are candidate adapters. Prefer declarative specifications and exportable open formats.

## 7. Data visualization quality review

Record the analytical task, data source, transformations, chart rationale, uncertainty semantics, accessibility checks, known limitations and reviewer. A visually attractive chart can still be statistically invalid.
