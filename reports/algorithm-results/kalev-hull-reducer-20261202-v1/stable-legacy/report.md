# Hull reducer benchmark

Deterministic finite-binary64 point-cloud benchmark. Timing excludes dataset generation, registration, and workspace creation; it includes reduction, LP/phase-I work, and exact certificate checks performed by the reducer, and optional epsilon cleanup.

- Dimensions: 3 4 5 6 8
- Target points: 96
- Repetitions: 3
- Warmups: 0
- Per-run timeout: 60000 ms
- Epsilon finish: disabled
- Master seed: 20261129

Quality is measured against constructed ground truth: `missing` counts true extreme coordinates absent from the output, `extra` counts retained non-extreme coordinates, and `dups` counts repeated retained coordinates. `minimal` requires the exact unique extreme coordinate set. BTULSHOR and the legacy Shorikov-school entries have no exact deletion certificates; their quality is therefore reported independently. `certificates_valid` covers native reducer deletions only; `epsilon_removals` counts additional tolerance-only deletions. The two A44 provider IDs share one implementation.

## Aggregate

`finished` counts complete reducer phases and completed approximate runs; it does not imply minimality. Times are medians of per-dataset median runtimes. Work columns are totals.

| algorithm | datasets | finished | minimal | lost vertices | median ms | native ms | finish ms | mean retained | mean extra | epsilon removed | epsilon fallback | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| legacy-shorikov | 90 | 90 | 90 | 0 | 6.0671805 | 6.0671805 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 0 | 9144 | 61051 | 0 |
| legacy-goranov | 90 | 90 | 90 | 0 | 8.9615055 | 8.9615055 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 0 | 15258 | 107175 | 0 |
| legacy-bulaev | 90 | 90 | 50 | 0 | 0.6666425 | 0.6666425 | 0 | 25.71111111 | 0.8333333333 | 0 | 0 | 0 | 0 | 0 | 1877 | 18649 | 49646 |

Invalid exact-certificate results: 0.

### Minimal outputs by family

| algorithm | simplex | cube | crosspolytope | sphere | affine-slice | ill-conditioned-simplex |
|---|---:|---:|---:|---:|---:|---:|
| legacy-shorikov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-goranov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-bulaev | 9/15 | 7/15 | 4/15 | 15/15 | 6/15 | 9/15 |

## d3-simplex-shuffled-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.51557 | 3.51557 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 384 | 0 | completed |
| legacy-goranov | 4.77608 | 4.77608 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 142 | 580 | 0 | completed |
| legacy-bulaev | 0.137659 | 0.137659 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-simplex-vertices-first-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.248564 | 3.248564 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 381 | 0 | completed |
| legacy-goranov | 2.875607 | 2.875607 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 471 | 0 | completed |
| legacy-bulaev | 0.070121 | 0.070121 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-simplex-vertices-last-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.775593 | 3.775593 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 380 | 0 | completed |
| legacy-goranov | 4.511238 | 4.511238 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 141 | 574 | 0 | completed |
| legacy-bulaev | 0.07082 | 0.07082 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-cube-shuffled-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.096378 | 3.096378 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 470 | 0 | completed |
| legacy-goranov | 3.713503 | 3.713503 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130 | 587 | 0 | completed |
| legacy-bulaev | 0.521162 | 0.521162 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 48 | 442 | completed |
## d3-cube-vertices-first-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.752683 | 4.752683 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 475 | 0 | completed |
| legacy-goranov | 3.403544 | 3.403544 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 534 | 0 | completed |
| legacy-bulaev | 0.492876 | 0.492876 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 394 | completed |
## d3-cube-vertices-last-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.905427 | 4.905427 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 455 | 0 | completed |
| legacy-goranov | 4.531982 | 4.531982 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148 | 726 | 0 | completed |
| legacy-bulaev | 0.382386 | 0.382386 | 0 | 11/8 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 49 | 481 | completed |
## d3-crosspolytope-shuffled-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.421423 | 3.421423 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 387 | 0 | completed |
| legacy-goranov | 5.143379 | 5.143379 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 739 | 0 | completed |
| legacy-bulaev | 0.212808 | 0.212808 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-crosspolytope-vertices-first-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.502439 | 3.502439 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 389 | 0 | completed |
| legacy-goranov | 6.079053 | 6.079053 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.189482 | 0.189482 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-crosspolytope-vertices-last-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.445589 | 2.445589 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 378 | 0 | completed |
| legacy-goranov | 6.729283 | 6.729283 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.1591 | 0.1591 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-sphere-shuffled-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.298919 | 4.298919 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 4.925263 | 4.925263 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 749 | 0 | completed |
| legacy-bulaev | 1.141848 | 1.141848 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 287 | completed |
## d3-sphere-vertices-first-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.240392 | 3.240392 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 6.174318 | 6.174318 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 1.012361 | 1.012361 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
## d3-sphere-vertices-last-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.94894 | 3.94894 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.65169 | 5.65169 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 1.181378 | 1.181378 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
## d3-affine-slice-shuffled-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.091978 | 3.091978 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.303042 | 2.303042 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 116 | 402 | 0 | completed |
| legacy-bulaev | 0.103646 | 0.103646 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
## d3-affine-slice-vertices-first-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.070676 | 3.070676 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.129275 | 2.129275 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 358 | 0 | completed |
| legacy-bulaev | 0.124948 | 0.124948 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 158 | completed |
## d3-affine-slice-vertices-last-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.225725 | 3.225725 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 338 | 0 | completed |
| legacy-goranov | 2.582062 | 2.582062 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 119 | 417 | 0 | completed |
| legacy-bulaev | 0.131163 | 0.131163 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
## d3-ill-conditioned-simplex-shuffled-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.822528 | 2.822528 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 3.482884 | 3.482884 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 519 | 0 | completed |
| legacy-bulaev | 0.201285 | 0.201285 | 0 | 5/4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 8 | 142 | completed |
## d3-ill-conditioned-simplex-vertices-first-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.032194 | 3.032194 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 320 | 0 | completed |
| legacy-goranov | 3.790539 | 3.790539 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 511 | 0 | completed |
| legacy-bulaev | 0.170973 | 0.170973 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-ill-conditioned-simplex-vertices-last-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.117471 | 3.117471 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 4.28537 | 4.28537 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 518 | 0 | completed |
| legacy-bulaev | 0.249616 | 0.249616 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 17 | 202 | completed |
## d4-simplex-shuffled-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.664053 | 4.664053 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 486 | 0 | completed |
| legacy-goranov | 4.645685 | 4.645685 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 733 | 0 | completed |
| legacy-bulaev | 0.120547 | 0.120547 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 136 | completed |
## d4-simplex-vertices-first-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.793191 | 4.793191 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 3.806672 | 3.806672 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 123 | 618 | 0 | completed |
| legacy-bulaev | 0.168529 | 0.168529 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
## d4-simplex-vertices-last-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.459416 | 4.459416 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 7.638137 | 7.638137 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 163 | 920 | 0 | completed |
| legacy-bulaev | 0.30067 | 0.30067 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 201 | completed |
## d4-cube-shuffled-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.028907 | 6.028907 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 670 | 0 | completed |
| legacy-goranov | 7.446422 | 7.446422 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 981 | 0 | completed |
| legacy-bulaev | 1.713994 | 1.713994 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 138 | 1027 | completed |
## d4-cube-vertices-first-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.254707 | 5.254707 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 618 | 0 | completed |
| legacy-goranov | 4.77147 | 4.77147 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 117 | 856 | 0 | completed |
| legacy-bulaev | 1.796687 | 1.796687 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 172 | 1068 | completed |
## d4-cube-vertices-last-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.972195 | 5.972195 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 613 | 0 | completed |
| legacy-goranov | 9.219082 | 9.219082 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 173 | 1210 | 0 | completed |
| legacy-bulaev | 1.056012 | 1.056012 | 0 | 18/16 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 137 | 1073 | completed |
## d4-crosspolytope-shuffled-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.378539 | 4.378539 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 484 | 0 | completed |
| legacy-goranov | 9.756029 | 9.756029 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 184 | 976 | 0 | completed |
| legacy-bulaev | 0.246612 | 0.246612 | 0 | 10/8 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 230 | completed |
## d4-crosspolytope-vertices-first-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.123684 | 5.123684 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | completed |
| legacy-goranov | 7.540848 | 7.540848 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 0.413395 | 0.413395 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 227 | completed |
## d4-crosspolytope-vertices-last-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.554681 | 3.554681 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 474 | 0 | completed |
| legacy-goranov | 9.70693 | 9.70693 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 0.414652 | 0.414652 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 227 | completed |
## d4-sphere-shuffled-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.320707 | 6.320707 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 7.666982 | 7.666982 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 865 | 0 | completed |
| legacy-bulaev | 1.276014 | 1.276014 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-sphere-vertices-first-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.255614 | 6.255614 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 8.491259 | 8.491259 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 1.141429 | 1.141429 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-sphere-vertices-last-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.159862 | 5.159862 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 8.653502 | 8.653502 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 1.20296 | 1.20296 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-affine-slice-shuffled-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.37002 | 3.37002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 324 | 0 | completed |
| legacy-goranov | 2.468288 | 2.468288 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 336 | 0 | completed |
| legacy-bulaev | 0.220981 | 0.220981 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 197 | completed |
## d4-affine-slice-vertices-first-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.210081 | 3.210081 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 328 | 0 | completed |
| legacy-goranov | 1.914511 | 1.914511 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 287 | 0 | completed |
| legacy-bulaev | 0.283908 | 0.283908 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 197 | completed |
## d4-affine-slice-vertices-last-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.802272 | 3.802272 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 318 | 0 | completed |
| legacy-goranov | 2.265817 | 2.265817 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 363 | 0 | completed |
| legacy-bulaev | 0.281324 | 0.281324 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 13 | 196 | completed |
## d4-ill-conditioned-simplex-shuffled-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.567671 | 4.567671 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 386 | 0 | completed |
| legacy-goranov | 6.755893 | 6.755893 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 717 | 0 | completed |
| legacy-bulaev | 0.275248 | 0.275248 | 0 | 6/5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 142 | completed |
## d4-ill-conditioned-simplex-vertices-first-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.585971 | 3.585971 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 385 | 0 | completed |
| legacy-goranov | 7.262039 | 7.262039 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 177 | 727 | 0 | completed |
| legacy-bulaev | 0.140872 | 0.140872 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
## d4-ill-conditioned-simplex-vertices-last-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.008724 | 5.008724 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 397 | 0 | completed |
| legacy-goranov | 7.644075 | 7.644075 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 733 | 0 | completed |
| legacy-bulaev | 0.407388 | 0.407388 | 0 | 6/5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 16 | 186 | completed |
## d5-simplex-shuffled-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.607409 | 6.607409 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 578 | 0 | completed |
| legacy-goranov | 8.963531 | 8.963531 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1046 | 0 | completed |
| legacy-bulaev | 0.227126 | 0.227126 | 0 | 7/6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 19 | 171 | completed |
## d5-simplex-vertices-first-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.206724 | 6.206724 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 5.984906 | 5.984906 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 712 | 0 | completed |
| legacy-bulaev | 0.181659 | 0.181659 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
## d5-simplex-vertices-last-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.061454 | 5.061454 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 587 | 0 | completed |
| legacy-goranov | 10.495307 | 10.495307 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 158 | 1058 | 0 | completed |
| legacy-bulaev | 0.214834 | 0.214834 | 0 | 7/6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 19 | 192 | completed |
## d5-cube-shuffled-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.38468 | 8.38468 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 740 | 0 | completed |
| legacy-goranov | 9.856322 | 9.856322 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 1113 | 0 | completed |
| legacy-bulaev | 2.701072 | 2.701072 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | 257 | 1580 | completed |
## d5-cube-vertices-first-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.144843 | 7.144843 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 702 | 0 | completed |
| legacy-goranov | 8.298704 | 8.298704 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127 | 1007 | 0 | completed |
| legacy-bulaev | 6.163353 | 6.163353 | 0 | 33/32 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53 | 396 | 1897 | completed |
## d5-cube-vertices-last-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.13758 | 7.13758 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 704 | 0 | completed |
| legacy-goranov | 15.186529 | 15.186529 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1410 | 0 | completed |
| legacy-bulaev | 2.873303 | 2.873303 | 0 | 34/32 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | 283 | 2091 | completed |
## d5-crosspolytope-shuffled-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.983301 | 4.983301 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 577 | 0 | completed |
| legacy-goranov | 12.361137 | 12.361137 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1176 | 0 | completed |
| legacy-bulaev | 0.631931 | 0.631931 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 312 | completed |
## d5-crosspolytope-vertices-first-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.817006 | 5.817006 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 12.166418 | 12.166418 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 0.390976 | 0.390976 | 0 | 11/10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 293 | completed |
## d5-crosspolytope-vertices-last-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.144006 | 6.144006 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 569 | 0 | completed |
| legacy-goranov | 12.136456 | 12.136456 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 0.390627 | 0.390627 | 0 | 11/10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 293 | completed |
## d5-sphere-shuffled-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.807785 | 6.807785 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 10.505923 | 10.505923 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.98149 | 0.98149 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-sphere-vertices-first-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 10.419319 | 10.419319 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 12.291505 | 12.291505 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.926245 | 0.926245 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-sphere-vertices-last-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.536308 | 7.536308 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 644 | 0 | completed |
| legacy-goranov | 11.417501 | 11.417501 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 1.094635 | 1.094635 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-affine-slice-shuffled-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.162726 | 5.162726 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 440 | 0 | completed |
| legacy-goranov | 4.349485 | 4.349485 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 573 | 0 | completed |
| legacy-bulaev | 0.551822 | 0.551822 | 0 | 11/8 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 55 | 490 | completed |
## d5-affine-slice-vertices-first-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.898095 | 3.898095 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 423 | 0 | completed |
| legacy-goranov | 2.593655 | 2.593655 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 407 | 0 | completed |
| legacy-bulaev | 0.763863 | 0.763863 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 79 | 600 | completed |
## d5-affine-slice-vertices-last-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.273847 | 3.273847 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 417 | 0 | completed |
| legacy-goranov | 5.106014 | 5.106014 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 128 | 626 | 0 | completed |
| legacy-bulaev | 0.781463 | 0.781463 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 65 | 591 | completed |
## d5-ill-conditioned-simplex-shuffled-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.291725 | 4.291725 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 432 | 0 | completed |
| legacy-goranov | 8.2253 | 8.2253 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 789 | 0 | completed |
| legacy-bulaev | 0.312124 | 0.312124 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 18 | 185 | completed |
## d5-ill-conditioned-simplex-vertices-first-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.476038 | 4.476038 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 430 | 0 | completed |
| legacy-goranov | 8.165725 | 8.165725 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 784 | 0 | completed |
| legacy-bulaev | 0.186897 | 0.186897 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
## d5-ill-conditioned-simplex-vertices-last-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.365618 | 4.365618 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 437 | 0 | completed |
| legacy-goranov | 8.95948 | 8.95948 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 798 | 0 | completed |
| legacy-bulaev | 0.643455 | 0.643455 | 0 | 12/6 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 540 | completed |
## d6-simplex-shuffled-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.605732 | 6.605732 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 685 | 0 | completed |
| legacy-goranov | 9.899624 | 9.899624 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 153 | 1071 | 0 | completed |
| legacy-bulaev | 0.311496 | 0.311496 | 0 | 8/7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 21 | 190 | completed |
## d6-simplex-vertices-first-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.129616 | 8.129616 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 683 | 0 | completed |
| legacy-goranov | 5.955503 | 5.955503 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 769 | 0 | completed |
| legacy-bulaev | 0.147436 | 0.147436 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
## d6-simplex-vertices-last-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.003413 | 7.003413 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 695 | 0 | completed |
| legacy-goranov | 15.206503 | 15.206503 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 175 | 1299 | 0 | completed |
| legacy-bulaev | 0.433929 | 0.433929 | 0 | 8/7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 28 | 274 | completed |
## d6-cube-shuffled-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 12.372172 | 12.372172 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 905 | 0 | completed |
| legacy-goranov | 18.453251 | 18.453251 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1545 | 0 | completed |
| legacy-bulaev | 8.122492 | 8.122492 | 0 | 65/64 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 524 | 2153 | completed |
## d6-cube-vertices-first-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 14.211254 | 14.211254 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 927 | 0 | completed |
| legacy-goranov | 15.217608 | 15.217608 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1423 | 0 | completed |
| legacy-bulaev | 11.083516 | 11.083516 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 76 | 703 | 2038 | completed |
## d6-cube-vertices-last-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 9.60489 | 9.60489 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 912 | 0 | completed |
| legacy-goranov | 24.661233 | 24.661233 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1734 | 0 | completed |
| legacy-bulaev | 5.960042 | 5.960042 | 0 | 66/64 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 353 | 1844 | completed |
## d6-crosspolytope-shuffled-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.19939 | 7.19939 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 686 | 0 | completed |
| legacy-goranov | 18.759159 | 18.759159 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1480 | 0 | completed |
| legacy-bulaev | 1.07459 | 1.07459 | 0 | 14/12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 63 | 406 | completed |
## d6-crosspolytope-vertices-first-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.624518 | 7.624518 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 678 | 0 | completed |
| legacy-goranov | 16.917494 | 16.917494 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 0.701284 | 0.701284 | 0 | 13/12 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 77 | 410 | completed |
## d6-crosspolytope-vertices-last-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.219503 | 8.219503 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 666 | 0 | completed |
| legacy-goranov | 19.894582 | 19.894582 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 0.921008 | 0.921008 | 0 | 13/12 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 77 | 410 | completed |
## d6-sphere-shuffled-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.853809 | 8.853809 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 10.955356 | 10.955356 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1102 | 0 | completed |
| legacy-bulaev | 1.505445 | 1.505445 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 452 | completed |
## d6-sphere-vertices-first-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 12.022473 | 12.022473 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 14.211184 | 14.211184 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.932391 | 1.932391 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
## d6-sphere-vertices-last-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.394598 | 8.394598 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 721 | 0 | completed |
| legacy-goranov | 11.001173 | 11.001173 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 2.0074 | 2.0074 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
## d6-affine-slice-shuffled-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.112016 | 8.112016 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 593 | 0 | completed |
| legacy-goranov | 7.140792 | 7.140792 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 823 | 0 | completed |
| legacy-bulaev | 1.637936 | 1.637936 | 0 | 20/16 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 117 | 946 | completed |
## d6-affine-slice-vertices-first-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.105454 | 6.105454 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 536 | 0 | completed |
| legacy-goranov | 4.908849 | 4.908849 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 677 | 0 | completed |
| legacy-bulaev | 3.000066 | 3.000066 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 36 | 199 | 1069 | completed |
## d6-affine-slice-vertices-last-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.758059 | 5.758059 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 537 | 0 | completed |
| legacy-goranov | 12.560955 | 12.560955 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 166 | 1097 | 0 | completed |
| legacy-bulaev | 1.402568 | 1.402568 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 131 | 1092 | completed |
## d6-ill-conditioned-simplex-shuffled-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.10727 | 6.10727 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 499 | 0 | completed |
| legacy-goranov | 9.853667 | 9.853667 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 911 | 0 | completed |
| legacy-bulaev | 0.394188 | 0.394188 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 14 | 157 | completed |
## d6-ill-conditioned-simplex-vertices-first-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.322663 | 6.322663 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 498 | 0 | completed |
| legacy-goranov | 9.505505 | 9.505505 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 899 | 0 | completed |
| legacy-bulaev | 0.27441 | 0.27441 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
## d6-ill-conditioned-simplex-vertices-last-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.990284 | 5.990284 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 509 | 0 | completed |
| legacy-goranov | 9.848988 | 9.848988 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 912 | 0 | completed |
| legacy-bulaev | 0.934487 | 0.934487 | 0 | 12/7 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 50 | 418 | completed |
## d8-simplex-shuffled-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 13.520865 | 13.520865 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 913 | 0 | completed |
| legacy-goranov | 19.737088 | 19.737088 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1429 | 0 | completed |
| legacy-bulaev | 0.675372 | 0.675372 | 0 | 10/9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 37 | 247 | completed |
## d8-simplex-vertices-first-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 13.2093 | 13.2093 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 881 | 0 | completed |
| legacy-goranov | 6.563688 | 6.563688 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 920 | 0 | completed |
| legacy-bulaev | 0.395726 | 0.395726 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
## d8-simplex-vertices-last-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 13.183808 | 13.183808 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 880 | 0 | completed |
| legacy-goranov | 27.393315 | 27.393315 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 165 | 1823 | 0 | completed |
| legacy-bulaev | 0.844111 | 0.844111 | 0 | 10/9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 56 | 405 | completed |
## d8-cube-shuffled-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 181.447241 | 181.447241 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3714 | 0 | completed |
| legacy-goranov | 309.801589 | 309.801589 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 514 | 7483 | 0 | completed |
| legacy-bulaev | 238.222972 | 238.222972 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 233 | 3589 | 1825 | completed |
## d8-cube-vertices-first-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 175.596081 | 175.596081 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 370.605672 | 370.605672 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 512 | 7737 | 0 | completed |
| legacy-bulaev | 206.743896 | 206.743896 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 253 | 3432 | 1560 | completed |
## d8-cube-vertices-last-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 182.471753 | 182.471753 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 386.009059 | 386.009059 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 519 | 7956 | 0 | completed |
| legacy-bulaev | 191.75537 | 191.75537 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 224 | 3064 | 1560 | completed |
## d8-crosspolytope-shuffled-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 14.576458 | 14.576458 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 876 | 0 | completed |
| legacy-goranov | 28.642301 | 28.642301 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1761 | 0 | completed |
| legacy-bulaev | 1.643524 | 1.643524 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 117 | 538 | completed |
## d8-crosspolytope-vertices-first-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 15.130445 | 15.130445 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 865 | 0 | completed |
| legacy-goranov | 29.434938 | 29.434938 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1746 | 0 | completed |
| legacy-bulaev | 1.597707 | 1.597707 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 99 | 452 | completed |
## d8-crosspolytope-vertices-last-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 12.693446 | 12.693446 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 848 | 0 | completed |
| legacy-goranov | 31.08363 | 31.08363 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1750 | 0 | completed |
| legacy-bulaev | 1.798153 | 1.798153 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 99 | 452 | completed |
## d8-sphere-shuffled-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 17.210831 | 17.210831 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 953 | 0 | completed |
| legacy-goranov | 24.202091 | 24.202091 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 1.791449 | 1.791449 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-sphere-vertices-first-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 17.542022 | 17.542022 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 960 | 0 | completed |
| legacy-goranov | 24.120097 | 24.120097 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1385 | 0 | completed |
| legacy-bulaev | 1.522208 | 1.522208 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-sphere-vertices-last-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 13.906882 | 13.906882 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 947 | 0 | completed |
| legacy-goranov | 23.661444 | 23.661444 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 2.630532 | 2.630532 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-affine-slice-shuffled-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 19.552565 | 19.552565 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 991 | 0 | completed |
| legacy-goranov | 27.699433 | 27.699433 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 161 | 1546 | 0 | completed |
| legacy-bulaev | 11.243594 | 11.243594 | 0 | 67/64 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 518 | 1923 | completed |
## d8-affine-slice-vertices-first-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 22.878584 | 22.878584 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 971 | 0 | completed |
| legacy-goranov | 29.256562 | 29.256562 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1512 | 0 | completed |
| legacy-bulaev | 21.468892 | 21.468892 | 0 | 66/64 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 83 | 691 | 2079 | completed |
## d8-affine-slice-vertices-last-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 16.813569 | 16.813569 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 969 | 0 | completed |
| legacy-goranov | 40.937437 | 40.937437 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1826 | 0 | completed |
| legacy-bulaev | 7.622982 | 7.622982 | 0 | 67/64 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 341 | 1968 | completed |
## d8-ill-conditioned-simplex-shuffled-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 12.536302 | 12.536302 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 605 | 0 | completed |
| legacy-goranov | 18.246728 | 18.246728 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 1077 | 0 | completed |
| legacy-bulaev | 0.657913 | 0.657913 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 36 | 244 | completed |
## d8-ill-conditioned-simplex-vertices-first-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.144354 | 7.144354 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 596 | 0 | completed |
| legacy-goranov | 16.423431 | 16.423431 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1041 | 0 | completed |
| legacy-bulaev | 0.24738 | 0.24738 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
## d8-ill-conditioned-simplex-vertices-last-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 12.212723 | 12.212723 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 607 | 0 | completed |
| legacy-goranov | 17.981677 | 17.981677 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1056 | 0 | completed |
| legacy-bulaev | 1.298364 | 1.298364 | 0 | 14/9 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 77 | 438 | completed |

## Files

- `datasets.csv` and `datasets/*.csv`: generated point sets and ground-truth labels.
- `raw_results.csv`: every measured repetition.
- `summary.csv`: median timing and quality/work aggregates.
