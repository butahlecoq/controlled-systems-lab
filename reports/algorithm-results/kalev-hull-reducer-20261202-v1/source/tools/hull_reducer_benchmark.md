# N-dimensional hull reducer benchmark

`hull_reducer_benchmark` compares point-cloud redundancy reducers on deterministic finite-binary64 datasets. It is intentionally separate from the H-to-V Qhull converter: this benchmark starts with candidate points and measures which source points survive.

## Build and run

```bash
cmake -S . -B build/dev -DCSL_BUILD_HULL_REDUCER_BENCHMARK=ON
cmake --build build/dev --target hull_reducer_benchmark

build/dev/hull_reducer_benchmark \
  --dimensions 3,4,5,6 \
  --points 96 \
  --repeats 3 \
  --output-dir build/hull-reducer-benchmark
```

For a MATLAB-style comparison, append `--epsilon-finish --epsilon 1e-9` to the command. Start with a small epsilon and increase it only while monitoring `missing_extremes`.

Use `--orders shuffled,vertices-first,vertices-last` for the full order-sensitivity matrix. Other useful options:

- `--families simplex,cube,crosspolytope,sphere,affine-slice,ill-conditioned-simplex`
- `--algorithms lp,basis,ordered,a43,a43-order,a43-tie,a44,a44-paper,grouped,recursive,btulshor,legacy-shorikov,legacy-goranov,legacy-bulaev,legacy-kalev`
- `--warmup N`, `--timeout-ms N`, and `--seed N`
- `--epsilon-finish` and `--epsilon 1e-5` enable a MATLAB-style tolerance cleanup
- `--list` prints the available families and provider IDs.

With `BUILD_TESTING=ON`, the `hull_reducer_benchmark_smoke` CTest contract runs a small matrix and checks dataset generation, quality, certificates, and work counters.

## Dataset families

Every family includes duplicate extreme and non-extreme coordinates and has constructed ground truth for its unique extreme coordinates.

| Family | Shape | Purpose |
|---|---|---|
| `simplex` | Standard simplex plus edge, face, centroid-like, duplicate, and random dyadic interior points | Low vertex count and high redundancy |
| `cube` | All cube corners plus grid, face, edge, center, and duplicate points | Many symmetries, exact dyadic coordinates, and degeneracies |
| `crosspolytope` | Signed coordinate axes plus face interiors, scaled vertices, sparse convex combinations, and duplicates | High ambient dimension with relatively few vertices |
| `sphere` | Antipodal Gaussian directions normalized onto a sphere, plus exact radial segments toward the origin | Low redundancy with independently checkable shell vertices |
| `affine-slice` | A lower-dimensional cube embedded in the ambient space | Affine-rank deficiency and lower-dimensional hulls |
| `ill-conditioned-simplex` | A dyadic near-singular affine image of a simplex | Numerical conditioning and near-coincident vertices |

The spherical family uses antipodal pairs so the origin is an exact midpoint of source points. Its non-extreme samples are shell vertices scaled by powers of two, which puts them exactly on source-point segments. Merely sampling inside the unit ball would not establish that a point lies inside the finite shell's convex hull.

`--points` is a target. A dataset grows when its known vertex set needs more room; for example, a 6D cube already has 64 corners and an 8D cube has 256. Input order can be shuffled, vertices-first, or vertices-last. Use the order variants to measure candidate-order sensitivity separately from geometry.

## Methods

The ten `HullReducerPort` registrations are all included, plus dimension-general BTULSHOR `KPABEP`/`MODIF`, three benchmark-only archived phase-I methods, and the Kalev completion adaptation:

- `lp`: input-order barycentric LP membership
- `basis`: built-in phase-I basis reuse
- `ordered`: bounding-box-ordered LP membership
- `a43`: certified basis reuse followed by a full recheck
- `a43-order`: A43 artificial basis with phase-I order
- `a43-tie`: A43 artificial basis with largest-norm tie breaking
- `a44`: farthest-first incremental LP with `d+1` seeds and a final recheck
- `a44-paper`: a second registration of the same A44 implementation
- `grouped`: grouped/QLPHULL-inspired streaming membership
- `recursive`: recursive split-and-merge membership
- `btulshor`: legacy epsilon-based `KPABEP` with `MODIF`
- `legacy-shorikov`: archived Python/MATLAB sequential phase-I redundancy removal
- `legacy-goranov`: normalized L-infinity pretender-set processing followed by the sequential pass
- `legacy-bulaev`: guarded normalized final-basis batch deletion
- `legacy-kalev`: Bulaev batch-deletion logic followed by sequential Shorikov reduction over only its survivors, with incremental tableau pivots in both phases

The last four entries are standalone benchmark reducers, not `HullReducerPort` registrations. Like BTULSHOR, they do not emit exact deletion certificates. Goranov, Bulaev, and Kalev are the three named Shorikov-school completion variants in this benchmark; sequential Shorikov remains the baseline.

The benchmark uses the built-in phase-I provider for `basis`, so it exercises basis reuse itself. Injecting HiGHS as that provider is supported by the API but falls back because HiGHS does not expose `phase_one::DiagnosticsView`.

### Implementation fidelity

These entries benchmark the implementations in this repository, not the original MATLAB programs:

- `basis` is a single-phase-I-basis bulk classifier. It is fast and certificate-safe, but one basis does not establish global irredundancy; `complete` therefore does not imply `minimal`.
- `a43` is a certificate-safe basis-reuse adaptation followed by an LP recheck. It is not the paper's per-candidate artificial-basis sequence; `a43-order` and `a43-tie` are the paper-informed variants.
- `a44` is a farthest-first incremental-LP adaptation. `a44-paper` is a second provider ID for the same implementation, not an independent algorithm.
- `recursive` is a lexicographically split, exact-LP split-and-merge implementation, not a port of a particular MATLAB divide-and-conquer codebase.
- `legacy-shorikov` translates the Python 2.7 `RedundancyRemoval`/`SimplexAlgorithm` loop and the equivalent MATLAB routine: fixed `eps=1e-6`, maximum reduced-cost entering, minimum-ratio leaving, and one candidate deletion at a time.
- `legacy-goranov` translates `Main_Hull_mods.m` plus `Simplex_Hull_shor.m`: stable normalized L-infinity ordering from the bounding-box center, `d+1` seeds, incremental pretender tests, then a full sequential pass. A zero-width coordinate disables the sort and preserves input order, matching the archived division's NaN ordering rather than inventing a geometric key.
- `legacy-bulaev` translates the older normalized `Simplex_Hull_mod.m` variant: a unit row, `sum(abs(tableau)) < 1 + eps`, structural-basis columns moved to the front, and batch deletion. The 2019 `< eps` variant is excluded because it stalled in the source audit. Pivot, call, dense-capacity, deadline, and no-forward-progress guards stop uncertain runs instead of looping.
- `legacy-kalev` is not a source-faithful legacy method. It keeps Bulaev's batch-deletion logic as a fast first phase, then runs the sequential phase-I reducer over the surviving indices. Both phases use incremental simplex-tableau pivots instead of rebuilding a dense LU solve after every pivot; the source-faithful `legacy-bulaev` and `legacy-shorikov` entries keep the original LU path. This targets the main observed source of leftovers: structural-basis columns that Bulaev moves past without checking. Both phases share the same pivot/call/deadline budgets, and the legacy work columns report their combined cost. It remains approximate and empirically validated, not formally exact.

The source-faithful C++ legacy entries use an LU solve with partial pivoting where MATLAB uses `B\M` and Python uses `np.linalg.inv(B) @ M`; this is mechanically equivalent but not promised to be bit-identical. The `legacy-kalev` adaptation instead uses incremental simplex-tableau pivots, so its floating-point path is not bit-identical to those entries. No MATLAB/Octave runtime was available for the source audit, so legacy numerical failures should be confirmed there before being described as definitive MATLAB bugs.

Consequently, a difference from earlier MATLAB results is not by itself evidence of a hull-preservation bug. Compare `status`, `minimal`, `missing`, `extra`, native certificates, and the epsilon-only fields together.

## Metrics

- **Time**: median wall time over fresh workspaces. Dataset generation, registration, and workspace creation are excluded; reducer execution, LP/phase-I work, reducer-side exact checks, and optional epsilon cleanup are included.
- **LP calls**: the reducer's reported logical LP calls; epsilon cleanup calls are reported separately.
- **HiGHS calls and pivots**: every instrumented HiGHS solve and the sum of native simplex iteration counts, including recursive child workspaces and epsilon cleanup.
- **Phase-I solves and pivots**: basis/A43 metrics from the built-in phase-I provider.
- **BTULSHOR calls and pivots**: `MODIF` invocations and accumulated pivots.
- **Legacy calls, pivots, and batch removals**: archived phase-I simplex invocations, accumulated pivots, and Bulaev's batch-deletion count.
- **Missing**: true extreme coordinates absent from the retained set.
- **Extra**: retained coordinates that are not extreme.
- **Duplicates**: repeated retained coordinates.
- **Minimal**: retained coordinates equal the exact unique ground-truth extreme set.
- **Certificates**: every `HullReducerPort` deletion certificate is independently rechecked as an exact binary64 convex combination, with partition and forward-dependency validation. BTULSHOR and the four legacy phase-I methods do not produce these certificates and are marked `na`.

The Markdown report includes overall and per-family aggregates followed by per-dataset tables. The `finished` aggregate counts completed phases, not necessarily minimal outputs.

## MATLAB-style epsilon finish

Pass `--epsilon-finish` to run a second, tolerance-based barycentric-LP cleanup after each successful native reducer. It is disabled by default. The native reducer runs unchanged; cleanup is skipped when its output is already minimal, timed out, or lost a known true vertex.

For each remaining candidate, cleanup solves a zero-objective barycentric feasibility LP against the other retained points. The LP bounds weights below by `-epsilon` and expands the unit-sum and coordinate equality rows by the same componentwise tolerance. A proposed deletion is accepted only when the returned witness also passes an independent long-double residual check:

- every weight is at least `-epsilon`;
- `abs(sum(weights) - 1) <= 2 * epsilon`;
- every coordinate satisfies `abs(sum(weights[i] * point[i]) - candidate) <= epsilon * (1 + abs(candidate))`.

Each comparison includes a `64 * binary64_epsilon` roundoff guard so a witness exactly on an LP bound is not rejected solely by accumulation order.

A completed infeasible result retains the candidate. Productive passes repeat so transient numerical failures get another chance. If the tolerance-expanded pass leaves extra points but has not lost a true vertex, cleanup restarts once from the native retained set with exact equality rows and nonnegative weights; the returned witness still has to pass the requested epsilon residual check. This robustness fallback is skipped when the relaxed pass lost a vertex, so epsilon-induced damage remains visible. `complete-epsilon` means no cleanup query remained uncertain, or the native output was already minimal despite an unresolved native status; `incomplete-epsilon` means at least one cleanup query remained uncertain; `stopped-epsilon` means the shared deadline expired.

The output keeps native and final results separate:

- `native_status`, `native_retained`, and `native_ms` describe the unmodified reducer.
- `epsilon_removals`, `epsilon_uncertain`, `epsilon_lp_calls`, `epsilon_fallback_calls`, and `finish_ms` describe cleanup.
- `milliseconds` is `native_ms + finish_ms`.
- `certificates_valid` and `native_certificates_valid` cover native exact deletion certificates only. Epsilon removals are deliberately **not** exact certificates.

This mode is useful for reproducing conventional tolerance-based MATLAB comparisons. It can also delete a genuine near-boundary vertex, so always inspect `missing_extremes` and sweep epsilon on adversarial data rather than treating minimality alone as correctness.

## Interpretation caveats

1. The exact reducers do not weaken certification to improve completion. A numerical LP can propose a valid real-arithmetic witness whose binary64 weights do not sum exactly to one or reconstruct the point exactly. Such candidates are retained and the result may be `incomplete`.
2. `basis` is a single-basis bulk classifier. Its `complete` status means the phase completed, not that the retained set is irredundant; use `minimal`, `extra`, and A43's final recheck when comparing removal quality.
3. BTULSHOR uses a fixed absolute `1e-5` epsilon and raw MODIF statuses. It is not scale invariant: direct probes collapse constructed simplices, cubes, and cross-polytopes to one retained point at scales from `1e-12` through `1e-6`, and can delete a true vertex `1e-5` outside a unit-scale face. The benchmark's `O(1)` coordinate families do not exercise that regime. It can be minimal on the constructed sets while still providing weaker evidence than an exact deletion certificate.
4. The legacy phase-I entries deliberately preserve approximate source semantics. `completed` means the loop finished, not that an exact certificate or minimal hull was proved. Bulaev can retain extras or stop on a no-progress guard; `legacy-kalev` removes the observed leftovers on the benchmark matrix but remains an approximate, empirically complete adaptation rather than a formal exactness guarantee. Inspect `missing`, `extra`, `diagnostic`, and the legacy work columns rather than treating timing alone as a correctness result.
5. A44's two provider IDs are aliases. Small timing differences between them are measurement noise, not an algorithmic difference.
6. All runs use one worker, one HiGHS thread, no cross-query warm start, and rotated algorithm order. Recursive parallelism is therefore not part of the default comparison.

## Outputs

- `datasets.csv`: dataset metadata and ground-truth vertex counts
- `datasets/*.csv`: point sets with `extreme_coordinate` labels
- `raw_results.csv`: every repetition, including native/epsilon status, removals, uncertainty, calls, and timing split
- `summary.csv`: median time and quality/work aggregates
- `report.md`: aggregate and per-dataset tables
