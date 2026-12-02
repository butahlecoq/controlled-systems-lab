# Hull reducer benchmark

Deterministic finite-binary64 point-cloud benchmark. Timing excludes dataset generation, registration, and workspace creation; it includes reduction, LP/phase-I work, and exact certificate checks performed by the reducer, and optional epsilon cleanup.

- Dimensions: 3 4 5 6 8
- Target points: 96
- Repetitions: 1
- Warmups: 0
- Per-run timeout: 30000 ms
- Epsilon finish: enabled (epsilon 1e-05)
- Master seed: 20261129

Quality is measured against constructed ground truth: `missing` counts true extreme coordinates absent from the output, `extra` counts retained non-extreme coordinates, and `dups` counts repeated retained coordinates. `minimal` requires the exact unique extreme coordinate set. BTULSHOR and the legacy Shorikov-school entries have no exact deletion certificates; their quality is therefore reported independently. `certificates_valid` covers native reducer deletions only; `epsilon_removals` counts additional tolerance-only deletions. The two A44 provider IDs share one implementation.

## Aggregate

`finished` counts complete reducer phases and completed approximate runs; it does not imply minimality. Times are medians of per-dataset median runtimes. Work columns are totals.

| algorithm | datasets | finished | minimal | lost vertices | median ms | native ms | finish ms | mean retained | mean extra | epsilon removed | epsilon fallback | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lp | 90 | 83 | 90 | 0 | 90.9830635 | 46.79133 | 41.727394 | 24.86666667 | 0 | 5962 | 0 | 187550 | 0 | 0 | 0 | 0 | 0 |
| basis | 90 | 81 | 90 | 0 | 45.1029685 | 1.264107 | 42.479033 | 24.86666667 | 0 | 5470 | 0 | 116445 | 1062 | 0 | 0 | 0 | 0 |
| ordered | 90 | 81 | 90 | 0 | 88.2392875 | 47.1901605 | 39.587851 | 24.86666667 | 0 | 5997 | 296 | 188992 | 0 | 0 | 0 | 0 | 0 |
| a43 | 90 | 84 | 90 | 0 | 83.969976 | 43.5614475 | 36.8721135 | 24.86666667 | 0 | 4770 | 0 | 179414 | 1062 | 0 | 0 | 0 | 0 |
| a43-order | 90 | 81 | 90 | 0 | 89.480305 | 50.0847305 | 38.4655255 | 24.86666667 | 0 | 5564 | 0 | 182021 | 21910 | 0 | 0 | 0 | 0 |
| a43-tie | 90 | 80 | 90 | 0 | 89.4916935 | 48.5431425 | 39.845289 | 24.86666667 | 0 | 5524 | 0 | 181627 | 14036 | 0 | 0 | 0 | 0 |
| a44 | 90 | 81 | 90 | 0 | 31.914932 | 31.914932 | 0 | 24.86666667 | 0 | 1528 | 0 | 157940 | 0 | 0 | 0 | 0 | 0 |
| a44-paper | 90 | 81 | 90 | 0 | 31.817189 | 31.817189 | 0 | 24.86666667 | 0 | 1528 | 0 | 157940 | 0 | 0 | 0 | 0 | 0 |
| grouped | 90 | 85 | 90 | 0 | 115.812242 | 73.562709 | 35.6305295 | 24.86666667 | 0 | 3601 | 0 | 193545 | 0 | 0 | 0 | 0 | 0 |
| recursive | 90 | 84 | 90 | 0 | 179.31992 | 140.034202 | 38.0610685 | 24.86666667 | 0 | 4560 | 285 | 316506 | 0 | 0 | 0 | 0 | 0 |
| btulshor | 90 | 90 | 90 | 0 | 88.6029535 | 88.6029535 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 62220 | 0 | 0 | 0 |
| legacy-shorikov | 90 | 90 | 90 | 0 | 5.567461 | 5.567461 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 0 | 9144 | 61051 | 0 |
| legacy-goranov | 90 | 90 | 90 | 0 | 9.1700205 | 9.1700205 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 0 | 15258 | 107175 | 0 |
| legacy-bulaev | 90 | 87 | 90 | 0 | 2.749298 | 0.728977 | 0 | 24.86666667 | 0 | 76 | 0 | 11168 | 0 | 0 | 1877 | 18649 | 49646 |

Invalid exact-certificate results: 0.

### Minimal outputs by family

| algorithm | simplex | cube | crosspolytope | sphere | affine-slice | ill-conditioned-simplex |
|---|---:|---:|---:|---:|---:|---:|
| lp | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| basis | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| ordered | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| a43 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| a43-order | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| a43-tie | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| a44 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| a44-paper | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| grouped | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| recursive | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| btulshor | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-shorikov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-goranov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-bulaev | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |

## d3-simplex-shuffled-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 67.010056 | 41.304677 | 25.705379 | 4/4 | 0 | 0 | 0 | 75 | 0 | 75 | 0 | 96 | 1042 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 32.609477 | 1.063764 | 31.545713 | 4/4 | 0 | 0 | 0 | 0 | 0 | 90 | 0 | 0 | 573 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 66.485263 | 39.656614 | 26.828649 | 4/4 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 96 | 1028 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 66.266588 | 40.050314 | 26.216274 | 4/4 | 0 | 0 | 0 | 76 | 0 | 75 | 0 | 94 | 1010 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 55.932403 | 33.412242 | 22.520161 | 4/4 | 0 | 0 | 0 | 66 | 0 | 63 | 0 | 89 | 891 | 46 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 64.541627 | 38.000448 | 26.541179 | 4/4 | 0 | 0 | 0 | 77 | 0 | 75 | 0 | 98 | 1042 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.216904 | 24.216904 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.882291 | 23.882291 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 97.041873 | 73.710496 | 23.331377 | 4/4 | 0 | 0 | 0 | 124 | 0 | 68 | 0 | 171 | 1372 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 99.928096 | 84.58393 | 15.344166 | 4/4 | 0 | 0 | 0 | 110 | 0 | 39 | 0 | 259 | 1247 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 62.603929 | 62.603929 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 384 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.41856 | 3.41856 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 384 | 0 | completed |
| legacy-goranov | 3.990846 | 3.990846 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 142 | 580 | 0 | completed |
| legacy-bulaev | 0.076547 | 0.076547 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-simplex-vertices-first-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 73.526183 | 42.999885 | 30.526298 | 4/4 | 0 | 0 | 0 | 78 | 0 | 77 | 0 | 96 | 1061 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 0.842226 | 0.842226 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 74.424561 | 46.098638 | 28.325923 | 4/4 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 96 | 1014 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 2.157422 | 2.157422 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 4 | 0 | 0 | 0 | 0 | complete |
| a43-order | 64.705756 | 38.61457 | 26.091186 | 4/4 | 0 | 0 | 0 | 79 | 0 | 77 | 0 | 97 | 1061 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 60.417383 | 38.074202 | 22.343181 | 4/4 | 0 | 0 | 0 | 74 | 0 | 73 | 0 | 96 | 987 | 50 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 23.657679 | 23.657679 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 350 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 20.668507 | 20.668507 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 350 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 21.392351 | 21.392351 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 351 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 96.394646 | 80.620532 | 15.774114 | 4/4 | 0 | 0 | 0 | 110 | 0 | 39 | 0 | 259 | 1247 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 59.269388 | 59.269388 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.714203 | 2.714203 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 381 | 0 | completed |
| legacy-goranov | 2.716718 | 2.716718 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 471 | 0 | completed |
| legacy-bulaev | 0.178726 | 0.178726 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-simplex-vertices-last-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 63.59806 | 35.383535 | 28.214525 | 4/4 | 0 | 0 | 0 | 81 | 0 | 80 | 0 | 96 | 1087 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 36.51414 | 0.691367 | 35.822773 | 4/4 | 0 | 0 | 0 | 0 | 0 | 88 | 0 | 0 | 542 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 65.684943 | 36.906931 | 28.778012 | 4/4 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 1012 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 58.447207 | 34.343307 | 24.1039 | 4/4 | 0 | 0 | 0 | 74 | 0 | 73 | 0 | 92 | 992 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 64.801161 | 38.450721 | 26.35044 | 4/4 | 0 | 0 | 0 | 83 | 0 | 80 | 0 | 98 | 1087 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 57.865842 | 34.597882 | 23.26796 | 4/4 | 0 | 0 | 0 | 73 | 0 | 62 | 0 | 96 | 804 | 141 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 20.437679 | 20.437679 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.343112 | 21.343112 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 128.137663 | 103.945064 | 24.192599 | 4/4 | 0 | 0 | 0 | 119 | 0 | 64 | 0 | 173 | 1266 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 94.570859 | 81.100975 | 13.469884 | 4/4 | 0 | 0 | 0 | 110 | 0 | 39 | 0 | 259 | 1247 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 61.190255 | 61.190255 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 383 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.626201 | 3.626201 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 380 | 0 | completed |
| legacy-goranov | 3.934065 | 3.934065 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 141 | 574 | 0 | completed |
| legacy-bulaev | 0.068236 | 0.068236 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-cube-shuffled-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 55.264992 | 32.45352 | 22.811472 | 8/8 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 96 | 936 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 42.689018 | 0.613074 | 42.075944 | 8/8 | 0 | 0 | 0 | 0 | 0 | 84 | 0 | 0 | 550 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 72.331115 | 45.239999 | 27.091116 | 8/8 | 0 | 0 | 0 | 70 | 0 | 70 | 0 | 96 | 985 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 60.041493 | 33.748393 | 26.2931 | 8/8 | 0 | 0 | 0 | 63 | 0 | 63 | 0 | 92 | 884 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 54.630407 | 35.460431 | 19.169976 | 8/8 | 0 | 0 | 0 | 67 | 0 | 55 | 0 | 97 | 789 | 205 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 61.451605 | 35.484388 | 25.967217 | 8/8 | 0 | 0 | 0 | 70 | 0 | 67 | 0 | 99 | 936 | 27 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 21.922522 | 21.922522 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.431807 | 25.431807 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 71.442793 | 52.413759 | 19.029034 | 8/8 | 0 | 0 | 0 | 100 | 0 | 53 | 0 | 167 | 1185 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 72.676344 | 65.590585 | 7.085759 | 8/8 | 0 | 0 | 0 | 54 | 0 | 15 | 0 | 226 | 1024 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 73.298776 | 73.298776 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 506 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.235434 | 3.235434 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 470 | 0 | completed |
| legacy-goranov | 3.407176 | 3.407176 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130 | 587 | 0 | completed |
| legacy-bulaev | 9.434269 | 0.359477 | 9.074792 | 8/8 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 79 | 0 | 0 | 9 | 48 | 442 | complete-epsilon |
## d3-cube-vertices-first-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 57.398319 | 32.76788 | 24.630439 | 8/8 | 0 | 0 | 0 | 72 | 0 | 72 | 0 | 96 | 1040 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 22.313148 | 0.60588 | 21.707268 | 8/8 | 0 | 0 | 0 | 0 | 0 | 57 | 0 | 0 | 409 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 62.341672 | 34.810342 | 27.53133 | 8/8 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 96 | 949 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 35.759426 | 19.266567 | 16.492859 | 8/8 | 0 | 0 | 0 | 44 | 0 | 44 | 0 | 65 | 658 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 18.08009 | 14.741289 | 3.338801 | 8/8 | 0 | 0 | 0 | 5 | 0 | 2 | 0 | 43 | 143 | 191 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 16.570174 | 13.23277 | 3.337404 | 8/8 | 0 | 0 | 0 | 5 | 0 | 1 | 0 | 38 | 134 | 192 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 27.081477 | 27.081477 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.408481 | 23.408481 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 27.33654 | 27.33654 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 366 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 68.560968 | 58.475772 | 10.085196 | 8/8 | 0 | 0 | 0 | 54 | 0 | 15 | 0 | 226 | 1024 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 56.217847 | 56.217847 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 381 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.380495 | 4.380495 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 475 | 0 | completed |
| legacy-goranov | 3.350883 | 3.350883 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 534 | 0 | completed |
| legacy-bulaev | 0.50426 | 0.50426 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 394 | completed |
## d3-cube-vertices-last-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 52.582498 | 31.715569 | 20.866929 | 8/8 | 0 | 0 | 0 | 63 | 0 | 63 | 0 | 96 | 887 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 28.13735 | 0.449853 | 27.687497 | 8/8 | 0 | 0 | 0 | 0 | 0 | 81 | 0 | 0 | 490 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 55.473542 | 33.048785 | 22.424757 | 8/8 | 0 | 0 | 0 | 69 | 0 | 68 | 0 | 96 | 973 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 51.346712 | 30.10543 | 21.241282 | 8/8 | 0 | 0 | 0 | 65 | 0 | 65 | 0 | 89 | 892 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 60.324841 | 32.94025 | 27.384591 | 8/8 | 0 | 0 | 0 | 73 | 0 | 71 | 0 | 94 | 927 | 26 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 57.046175 | 36.144744 | 20.901431 | 8/8 | 0 | 0 | 0 | 62 | 0 | 61 | 0 | 95 | 872 | 26 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 27.568835 | 27.568835 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 392 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.26796 | 23.26796 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 392 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 81.074714 | 61.965152 | 19.109562 | 8/8 | 0 | 0 | 0 | 98 | 0 | 57 | 0 | 176 | 1297 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 73.321475 | 64.004611 | 9.316864 | 8/8 | 0 | 0 | 0 | 54 | 0 | 15 | 0 | 226 | 1024 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 82.895078 | 82.895078 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 560 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.10895 | 3.10895 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 455 | 0 | completed |
| legacy-goranov | 4.466122 | 4.466122 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148 | 726 | 0 | completed |
| legacy-bulaev | 8.797519 | 0.559924 | 8.237595 | 8/8 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 83 | 0 | 0 | 10 | 49 | 481 | complete-epsilon |
## d3-crosspolytope-shuffled-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 73.625567 | 41.777019 | 31.848548 | 6/6 | 0 | 0 | 0 | 85 | 0 | 85 | 0 | 96 | 1034 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 37.476073 | 1.426594 | 36.049479 | 6/6 | 0 | 0 | 0 | 0 | 0 | 90 | 0 | 0 | 527 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 75.443068 | 44.279112 | 31.163956 | 6/6 | 0 | 0 | 0 | 88 | 0 | 88 | 0 | 96 | 1066 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 70.449778 | 40.00303 | 30.446748 | 6/6 | 0 | 0 | 0 | 85 | 0 | 85 | 0 | 96 | 1034 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 71.745838 | 39.524263 | 32.221575 | 6/6 | 0 | 0 | 0 | 92 | 0 | 85 | 0 | 103 | 1020 | 60 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 76.689749 | 46.169807 | 30.519942 | 6/6 | 0 | 0 | 0 | 97 | 0 | 84 | 0 | 108 | 996 | 128 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.389344 | 24.389344 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.62317 | 29.62317 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 24.132326 | 24.132326 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 367 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 162.807342 | 128.188647 | 34.618695 | 6/6 | 0 | 0 | 0 | 225 | 0 | 77 | 0 | 349 | 2105 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 65.965358 | 65.965358 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 389 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.06076 | 3.06076 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 387 | 0 | completed |
| legacy-goranov | 5.676345 | 5.676345 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 739 | 0 | completed |
| legacy-bulaev | 0.162662 | 0.162662 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-crosspolytope-vertices-first-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 130.016693 | 78.209094 | 51.807599 | 6/6 | 0 | 0 | 0 | 85 | 0 | 85 | 0 | 96 | 1060 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 23.216206 | 0.748916 | 22.46729 | 6/6 | 0 | 0 | 0 | 0 | 0 | 46 | 0 | 0 | 280 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 89.200491 | 51.472217 | 37.728274 | 6/6 | 0 | 0 | 0 | 87 | 0 | 87 | 0 | 96 | 1016 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 52.325967 | 29.524064 | 22.801903 | 6/6 | 0 | 0 | 0 | 46 | 0 | 46 | 0 | 52 | 568 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 33.556047 | 24.573308 | 8.982739 | 6/6 | 0 | 0 | 0 | 32 | 0 | 16 | 0 | 52 | 188 | 168 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 27.114441 | 17.687367 | 9.427074 | 6/6 | 0 | 0 | 0 | 19 | 0 | 9 | 0 | 42 | 112 | 160 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 36.671284 | 36.671284 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 24.550609 | 24.550609 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 23.560459 | 23.560459 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 315 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 220.419097 | 175.150184 | 45.268913 | 6/6 | 0 | 0 | 0 | 225 | 0 | 77 | 0 | 349 | 2105 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 67.609091 | 67.609091 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 378 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.016683 | 9.016683 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 389 | 0 | completed |
| legacy-goranov | 9.776355 | 9.776355 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.221399 | 0.221399 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-crosspolytope-vertices-last-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 68.161821 | 36.330314 | 31.831507 | 6/6 | 0 | 0 | 0 | 87 | 0 | 86 | 0 | 96 | 1053 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 44.009313 | 0.722028 | 43.287285 | 6/6 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 506 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 80.652938 | 48.314797 | 32.338141 | 6/6 | 0 | 0 | 0 | 86 | 0 | 86 | 0 | 96 | 1077 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 78.176408 | 47.555334 | 30.621074 | 6/6 | 0 | 0 | 0 | 84 | 0 | 84 | 0 | 95 | 986 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 79.056977 | 44.990663 | 34.066314 | 6/6 | 0 | 0 | 0 | 86 | 0 | 83 | 0 | 98 | 1030 | 66 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 88.258182 | 50.818775 | 37.439407 | 6/6 | 0 | 0 | 0 | 86 | 0 | 83 | 0 | 98 | 1023 | 65 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 27.480555 | 27.480555 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.290303 | 29.290303 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 39.619318 | 39.619318 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 316 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 177.425289 | 146.418129 | 31.00716 | 6/6 | 0 | 0 | 0 | 225 | 0 | 77 | 0 | 349 | 2105 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 60.66183 | 60.66183 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 386 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.61328 | 3.61328 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 378 | 0 | completed |
| legacy-goranov | 5.716924 | 5.716924 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.173628 | 0.173628 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-sphere-shuffled-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 120.834904 | 48.762205 | 72.072699 | 32/32 | 0 | 0 | 0 | 57 | 0 | 56 | 0 | 96 | 1185 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 59.056719 | 1.92394 | 57.132779 | 32/32 | 0 | 0 | 0 | 0 | 0 | 64 | 0 | 0 | 705 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 91.948987 | 43.904688 | 48.044299 | 32/32 | 0 | 0 | 0 | 61 | 0 | 61 | 0 | 96 | 1186 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 88.769775 | 43.32451 | 45.445265 | 32/32 | 0 | 0 | 0 | 57 | 0 | 56 | 0 | 96 | 1185 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 134.085763 | 88.925244 | 45.160519 | 32/32 | 0 | 0 | 0 | 117 | 0 | 56 | 0 | 187 | 1127 | 878 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 134.554054 | 84.702033 | 49.852021 | 32/32 | 0 | 0 | 0 | 117 | 0 | 56 | 0 | 187 | 1127 | 878 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 130.693533 | 76.974845 | 53.718688 | 32/32 | 0 | 0 | 0 | 113 | 1 | 56 | 0 | 181 | 1578 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 120.664419 | 72.067879 | 48.59654 | 32/32 | 0 | 0 | 0 | 113 | 1 | 56 | 0 | 181 | 1578 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 117.196969 | 72.936365 | 44.260604 | 32/32 | 0 | 0 | 0 | 114 | 0 | 57 | 0 | 183 | 1543 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 164.629731 | 124.147304 | 40.482427 | 32/32 | 0 | 0 | 0 | 165 | 0 | 50 | 0 | 355 | 2294 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 76.418342 | 76.418342 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.234108 | 3.234108 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 4.800596 | 4.800596 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 749 | 0 | completed |
| legacy-bulaev | 1.108394 | 1.108394 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 287 | completed |
## d3-sphere-vertices-first-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 102.247761 | 38.75146 | 63.496301 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 96 | 1183 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 66.705335 | 1.33133 | 65.374005 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 703 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 99.781427 | 51.565387 | 48.21604 | 32/32 | 0 | 0 | 0 | 61 | 1 | 61 | 0 | 96 | 1174 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 88.667666 | 41.176936 | 47.49073 | 32/32 | 0 | 0 | 0 | 60 | 0 | 60 | 0 | 95 | 1169 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 91.70845 | 45.0098 | 46.69865 | 32/32 | 0 | 0 | 0 | 58 | 1 | 57 | 0 | 109 | 1151 | 129 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 90.312307 | 47.481441 | 42.830866 | 32/32 | 0 | 0 | 0 | 58 | 1 | 57 | 0 | 109 | 1151 | 129 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 132.343831 | 77.767901 | 54.57593 | 32/32 | 0 | 0 | 0 | 113 | 1 | 56 | 0 | 180 | 1585 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 162.298262 | 116.511469 | 45.786793 | 32/32 | 0 | 0 | 0 | 113 | 1 | 56 | 0 | 180 | 1585 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 122.285174 | 73.092393 | 49.192781 | 32/32 | 0 | 0 | 0 | 116 | 0 | 57 | 0 | 185 | 1556 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 166.06729 | 120.287062 | 45.780228 | 32/32 | 0 | 0 | 0 | 165 | 0 | 50 | 0 | 355 | 2294 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 65.597709 | 65.597709 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.688919 | 3.688919 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 7.110902 | 7.110902 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 1.220561 | 1.220561 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
## d3-sphere-vertices-last-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 104.752436 | 37.256839 | 67.495597 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 96 | 1150 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 54.46991 | 1.379242 | 53.090668 | 32/32 | 0 | 0 | 0 | 0 | 0 | 62 | 0 | 0 | 672 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 112.215902 | 42.184408 | 70.031494 | 32/32 | 0 | 0 | 0 | 61 | 1 | 61 | 0 | 96 | 1174 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 94.783946 | 47.189361 | 47.594585 | 32/32 | 0 | 0 | 0 | 59 | 0 | 58 | 0 | 94 | 1132 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 134.358006 | 92.815936 | 41.54207 | 32/32 | 0 | 0 | 0 | 100 | 0 | 49 | 0 | 177 | 1056 | 1237 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 127.468714 | 89.704402 | 37.764312 | 32/32 | 0 | 0 | 0 | 100 | 0 | 49 | 0 | 177 | 1056 | 1233 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 118.743762 | 69.907385 | 48.836377 | 32/32 | 0 | 0 | 0 | 113 | 1 | 56 | 0 | 180 | 1585 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 123.907956 | 80.645814 | 43.262142 | 32/32 | 0 | 0 | 0 | 113 | 1 | 56 | 0 | 180 | 1585 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 113.040597 | 70.918348 | 42.122249 | 32/32 | 0 | 0 | 0 | 116 | 0 | 57 | 0 | 185 | 1556 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 169.922432 | 127.921011 | 42.001421 | 32/32 | 0 | 0 | 0 | 165 | 0 | 50 | 0 | 355 | 2294 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 83.781444 | 83.781444 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.280482 | 3.280482 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.374977 | 5.374977 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 1.196046 | 1.196046 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
## d3-affine-slice-shuffled-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 44.688735 | 30.067784 | 14.620951 | 4/4 | 0 | 0 | 0 | 51 | 0 | 51 | 0 | 96 | 533 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 20.412816 | 0.548121 | 19.864695 | 4/4 | 0 | 0 | 0 | 0 | 0 | 74 | 0 | 0 | 317 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 46.987309 | 25.508913 | 21.478396 | 4/4 | 0 | 0 | 0 | 52 | 0 | 52 | 0 | 96 | 487 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 38.873333 | 24.594679 | 14.278654 | 4/4 | 0 | 0 | 0 | 41 | 0 | 40 | 0 | 78 | 436 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 32.048576 | 22.524141 | 9.524435 | 4/4 | 0 | 0 | 0 | 37 | 0 | 33 | 0 | 70 | 345 | 35 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 27.646359 | 16.758049 | 10.88831 | 4/4 | 0 | 0 | 0 | 28 | 0 | 23 | 0 | 58 | 267 | 45 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 20.293735 | 20.293735 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 277 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.914558 | 22.914558 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 277 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 40.460705 | 34.285757 | 6.174948 | 4/4 | 0 | 0 | 0 | 41 | 0 | 21 | 0 | 129 | 528 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 54.62412 | 49.090672 | 5.533448 | 4/4 | 0 | 0 | 0 | 64 | 0 | 18 | 0 | 185 | 508 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 52.77156 | 52.77156 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 343 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.425126 | 3.425126 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.485959 | 2.485959 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 116 | 402 | 0 | completed |
| legacy-bulaev | 0.132491 | 0.132491 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
## d3-affine-slice-vertices-first-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 46.111559 | 28.841637 | 17.269922 | 4/4 | 0 | 0 | 0 | 49 | 0 | 49 | 0 | 96 | 519 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 12.884467 | 0.745983 | 12.138484 | 4/4 | 0 | 0 | 0 | 0 | 0 | 36 | 0 | 0 | 154 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 49.004346 | 32.225415 | 16.778931 | 4/4 | 0 | 0 | 0 | 52 | 0 | 52 | 0 | 96 | 522 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 17.996839 | 12.822797 | 5.174042 | 4/4 | 0 | 0 | 0 | 18 | 0 | 18 | 0 | 40 | 202 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 40.172677 | 27.976224 | 12.196453 | 4/4 | 0 | 0 | 0 | 44 | 0 | 43 | 0 | 84 | 442 | 22 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 40.607374 | 25.602781 | 15.004593 | 4/4 | 0 | 0 | 0 | 44 | 0 | 43 | 0 | 84 | 442 | 27 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 22.985169 | 22.985169 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 278 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.541461 | 23.541461 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 278 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 19.84423 | 19.84423 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 295 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 52.443791 | 46.926755 | 5.517036 | 4/4 | 0 | 0 | 0 | 64 | 0 | 18 | 0 | 185 | 508 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 46.122663 | 46.122663 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 285 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.492454 | 2.492454 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.508378 | 2.508378 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 358 | 0 | completed |
| legacy-bulaev | 0.198212 | 0.198212 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 158 | completed |
## d3-affine-slice-vertices-last-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 46.792868 | 30.694617 | 16.098251 | 4/4 | 0 | 0 | 0 | 53 | 0 | 53 | 0 | 96 | 535 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 21.170182 | 0.679423 | 20.490759 | 4/4 | 0 | 0 | 0 | 0 | 0 | 76 | 0 | 0 | 329 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 46.132161 | 29.91902 | 16.213141 | 4/4 | 0 | 0 | 0 | 52 | 0 | 52 | 0 | 96 | 546 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 34.145864 | 23.403104 | 10.74276 | 4/4 | 0 | 0 | 0 | 37 | 0 | 37 | 0 | 80 | 395 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 47.868855 | 32.350713 | 15.518142 | 4/4 | 0 | 0 | 0 | 48 | 0 | 47 | 0 | 92 | 498 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 39.009597 | 24.520228 | 14.489369 | 4/4 | 0 | 0 | 0 | 48 | 0 | 45 | 0 | 81 | 437 | 15 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.994665 | 24.994665 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 280 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 20.775784 | 20.775784 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 280 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 64.918983 | 54.591644 | 10.327339 | 4/4 | 0 | 0 | 0 | 59 | 0 | 29 | 0 | 140 | 545 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 52.396995 | 47.505815 | 4.89118 | 4/4 | 0 | 0 | 0 | 64 | 0 | 18 | 0 | 185 | 508 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 61.102323 | 61.102323 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 346 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.39286 | 2.39286 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 338 | 0 | completed |
| legacy-goranov | 2.501114 | 2.501114 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 119 | 417 | 0 | completed |
| legacy-bulaev | 0.109093 | 0.109093 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
## d3-ill-conditioned-simplex-shuffled-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 89.288212 | 55.100932 | 34.18728 | 4/4 | 0 | 0 | 0 | 70 | 0 | 70 | 0 | 96 | 835 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 49.637046 | 1.409413 | 48.227633 | 4/4 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 507 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 75.483716 | 48.466913 | 27.016803 | 4/4 | 0 | 0 | 0 | 66 | 0 | 66 | 0 | 96 | 749 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 63.506777 | 40.02552 | 23.481257 | 4/4 | 0 | 0 | 0 | 62 | 0 | 62 | 0 | 93 | 752 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 73.349829 | 46.917535 | 26.432294 | 4/4 | 0 | 0 | 0 | 61 | 0 | 60 | 0 | 93 | 740 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 60.537231 | 44.532778 | 16.004453 | 4/4 | 0 | 0 | 0 | 85 | 0 | 42 | 0 | 117 | 486 | 609 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 27.158582 | 27.158582 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.711031 | 29.711031 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 96.420904 | 69.943562 | 26.477342 | 4/4 | 0 | 0 | 0 | 85 | 0 | 51 | 0 | 159 | 975 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 127.950623 | 109.691459 | 18.259164 | 4/4 | 0 | 0 | 0 | 106 | 0 | 38 | 0 | 254 | 1111 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 52.196409 | 52.196409 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.24186 | 3.24186 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 4.773986 | 4.773986 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 519 | 0 | completed |
| legacy-bulaev | 3.164336 | 0.166993 | 2.997343 | 4/4 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 10 | 0 | 0 | 2 | 8 | 142 | complete-epsilon |
## d3-ill-conditioned-simplex-vertices-first-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 93.40687 | 54.153455 | 39.253415 | 4/4 | 0 | 0 | 0 | 61 | 1 | 61 | 0 | 96 | 772 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 2.308002 | 2.308002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 88.695114 | 54.217081 | 34.478033 | 4/4 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 801 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 4.034917 | 4.034917 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 3 | 4 | 0 | 0 | 0 | 0 | complete |
| a43-order | 93.538451 | 68.4891 | 25.049351 | 4/4 | 0 | 0 | 0 | 78 | 0 | 61 | 0 | 113 | 758 | 150 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 95.599353 | 50.279524 | 45.319829 | 4/4 | 0 | 0 | 0 | 62 | 1 | 61 | 0 | 97 | 772 | 6 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 32.001432 | 32.001432 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 31.851761 | 31.851761 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 117.804245 | 77.260009 | 40.544236 | 4/4 | 0 | 0 | 0 | 92 | 0 | 51 | 0 | 163 | 1106 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 207.055091 | 171.107861 | 35.94723 | 4/4 | 0 | 0 | 0 | 106 | 0 | 38 | 0 | 254 | 1111 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 101.148375 | 101.148375 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 316 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.589534 | 3.589534 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 320 | 0 | completed |
| legacy-goranov | 5.444679 | 5.444679 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 511 | 0 | completed |
| legacy-bulaev | 0.121386 | 0.121386 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-ill-conditioned-simplex-vertices-last-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 82.61096 | 50.444212 | 32.166748 | 4/4 | 0 | 0 | 0 | 68 | 0 | 68 | 0 | 96 | 754 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 36.34114 | 0.784396 | 35.556744 | 4/4 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 456 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 65.767146 | 40.881434 | 24.885712 | 4/4 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 801 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 56.1992 | 38.058487 | 18.140713 | 4/4 | 0 | 0 | 0 | 59 | 0 | 59 | 0 | 93 | 720 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 45.39449 | 35.446882 | 9.947608 | 4/4 | 0 | 0 | 0 | 63 | 0 | 29 | 0 | 102 | 339 | 526 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 41.797064 | 37.120787 | 4.676277 | 4/4 | 0 | 0 | 0 | 43 | 0 | 19 | 0 | 83 | 222 | 530 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 31.866148 | 31.866148 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 31.782617 | 31.782617 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 92.99138 | 63.997557 | 28.993823 | 4/4 | 0 | 0 | 0 | 90 | 0 | 53 | 0 | 162 | 1037 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 272.381044 | 255.393424 | 16.98762 | 4/4 | 0 | 0 | 0 | 106 | 0 | 38 | 0 | 254 | 1111 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 56.040238 | 56.040238 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.7105 | 3.7105 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 7.675854 | 7.675854 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 518 | 0 | completed |
| legacy-bulaev | 0.485961 | 0.485961 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 17 | 202 | completed |
## d4-simplex-shuffled-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 92.786391 | 59.006431 | 33.77996 | 5/5 | 0 | 0 | 0 | 82 | 0 | 82 | 0 | 96 | 1463 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 42.152281 | 0.391256 | 41.761025 | 5/5 | 0 | 0 | 0 | 0 | 0 | 83 | 0 | 0 | 662 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 80.359041 | 44.168411 | 36.19063 | 5/5 | 0 | 0 | 0 | 85 | 0 | 85 | 0 | 96 | 1410 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 73.453895 | 42.4929 | 30.960995 | 5/5 | 0 | 0 | 0 | 77 | 0 | 77 | 0 | 88 | 1329 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 78.046011 | 47.961674 | 30.084337 | 5/5 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 97 | 1463 | 12 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 77.706998 | 43.719467 | 33.987531 | 5/5 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 98 | 1463 | 31 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 26.127224 | 26.127224 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 431 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.180029 | 22.180029 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 431 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 105.694256 | 73.414922 | 32.279334 | 5/5 | 0 | 0 | 0 | 151 | 0 | 81 | 0 | 182 | 2017 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 141.734795 | 119.350129 | 22.384666 | 5/5 | 0 | 0 | 0 | 150 | 0 | 65 | 0 | 325 | 2416 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 74.103146 | 74.103146 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 487 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.792354 | 4.792354 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 486 | 0 | completed |
| legacy-goranov | 4.508306 | 4.508306 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 733 | 0 | completed |
| legacy-bulaev | 0.133189 | 0.133189 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 136 | completed |
## d4-simplex-vertices-first-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 79.734585 | 47.349789 | 32.384796 | 5/5 | 0 | 0 | 0 | 82 | 0 | 82 | 0 | 96 | 1448 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 0.652954 | 0.652954 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 76.744365 | 42.799507 | 33.944858 | 5/5 | 0 | 0 | 0 | 85 | 0 | 84 | 0 | 96 | 1426 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 2.812681 | 2.812681 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 6 | 5 | 0 | 0 | 0 | 0 | complete |
| a43-order | 82.320487 | 51.673642 | 30.646845 | 5/5 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 99 | 1440 | 80 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 77.429306 | 44.72631 | 32.702996 | 5/5 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 97 | 1448 | 17 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 23.971968 | 23.971968 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 448 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.456186 | 21.456186 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 448 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 26.046976 | 26.046976 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 449 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 136.50977 | 111.979136 | 24.530634 | 5/5 | 0 | 0 | 0 | 150 | 0 | 65 | 0 | 325 | 2416 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 67.518575 | 67.518575 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 475 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.17963 | 4.17963 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 5.59442 | 5.59442 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 123 | 618 | 0 | completed |
| legacy-bulaev | 0.083531 | 0.083531 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
## d4-simplex-vertices-last-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 72.308833 | 38.805587 | 33.503246 | 5/5 | 0 | 0 | 0 | 90 | 0 | 89 | 0 | 96 | 1473 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 33.798329 | 0.748846 | 33.049483 | 5/5 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 695 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 76.250302 | 41.549473 | 34.700829 | 5/5 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 96 | 1390 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 69.025697 | 38.14565 | 30.880047 | 5/5 | 0 | 0 | 0 | 84 | 0 | 83 | 0 | 94 | 1395 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 82.179755 | 49.961323 | 32.218432 | 5/5 | 0 | 0 | 0 | 84 | 0 | 82 | 0 | 97 | 1423 | 80 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 76.39711 | 45.663032 | 30.734078 | 5/5 | 0 | 0 | 0 | 87 | 0 | 82 | 0 | 100 | 1423 | 125 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.283533 | 24.283533 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 20.819156 | 20.819156 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 120.23433 | 80.602371 | 39.631959 | 5/5 | 0 | 0 | 0 | 128 | 0 | 81 | 0 | 186 | 1978 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 160.344846 | 131.269378 | 29.075468 | 5/5 | 0 | 0 | 0 | 150 | 0 | 65 | 0 | 325 | 2416 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 74.582752 | 74.582752 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 485 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.722512 | 4.722512 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 6.12117 | 6.12117 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 163 | 920 | 0 | completed |
| legacy-bulaev | 0.320156 | 0.320156 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 201 | completed |
## d4-cube-shuffled-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 82.843533 | 41.283654 | 41.559879 | 16/16 | 0 | 0 | 0 | 70 | 0 | 70 | 0 | 96 | 1472 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 46.84441 | 0.878473 | 45.965937 | 16/16 | 0 | 0 | 0 | 0 | 0 | 79 | 0 | 0 | 809 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 81.604535 | 43.687828 | 37.916707 | 16/16 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 96 | 1388 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 83.089517 | 41.096547 | 41.99297 | 16/16 | 0 | 0 | 0 | 67 | 0 | 66 | 0 | 95 | 1403 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 82.238072 | 43.581109 | 38.656963 | 16/16 | 0 | 0 | 0 | 68 | 0 | 64 | 0 | 99 | 1408 | 50 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 70.95718 | 37.907697 | 33.049483 | 16/16 | 0 | 0 | 0 | 67 | 0 | 66 | 0 | 97 | 1445 | 28 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 31.374669 | 31.374669 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 587 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 30.859444 | 30.859444 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 587 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 88.10802 | 61.434212 | 26.673808 | 16/16 | 0 | 0 | 0 | 85 | 0 | 53 | 0 | 176 | 1709 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 129.138008 | 101.56652 | 27.571488 | 16/16 | 0 | 0 | 0 | 96 | 0 | 37 | 0 | 315 | 2208 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 97.453799 | 97.453799 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 666 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.936299 | 4.936299 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 670 | 0 | completed |
| legacy-goranov | 10.25142 | 10.25142 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 981 | 0 | completed |
| legacy-bulaev | 13.567103 | 1.666222 | 11.900881 | 16/16 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 222 | 0 | 0 | 22 | 138 | 1027 | complete-epsilon |
## d4-cube-vertices-first-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 75.285642 | 37.285823 | 37.999819 | 16/16 | 0 | 0 | 0 | 64 | 0 | 63 | 0 | 96 | 1363 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 44.756692 | 0.526889 | 44.229803 | 16/16 | 0 | 0 | 0 | 0 | 0 | 73 | 0 | 0 | 786 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 71.581778 | 37.410701 | 34.171077 | 16/16 | 0 | 0 | 0 | 69 | 0 | 68 | 0 | 96 | 1451 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 79.018282 | 41.408741 | 37.609541 | 16/16 | 0 | 0 | 0 | 61 | 0 | 60 | 0 | 89 | 1300 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 46.718067 | 46.718067 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 63 | 91 | 438 | 0 | 0 | 0 | 0 | complete |
| a43-tie | 37.690629 | 37.690629 | 0 | 16/16 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 62 | 103 | 411 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 42.361596 | 42.361596 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 579 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 32.113878 | 32.113878 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 579 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 30.628546 | 30.628546 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 111 | 582 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 123.63061 | 101.347564 | 22.283046 | 16/16 | 0 | 0 | 0 | 96 | 0 | 37 | 0 | 315 | 2208 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 82.457726 | 82.457726 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 481 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.961791 | 4.961791 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 618 | 0 | completed |
| legacy-goranov | 7.024926 | 7.024926 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 117 | 856 | 0 | completed |
| legacy-bulaev | 3.134722 | 3.134722 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 172 | 1068 | completed |
## d4-cube-vertices-last-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 134.93916 | 68.428407 | 66.510753 | 16/16 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 1428 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 45.449245 | 1.05699 | 44.392255 | 16/16 | 0 | 0 | 0 | 0 | 0 | 79 | 0 | 0 | 799 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 66.157561 | 34.849382 | 31.308179 | 16/16 | 0 | 0 | 0 | 66 | 0 | 65 | 0 | 96 | 1364 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 85.384179 | 43.296503 | 42.087676 | 16/16 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 95 | 1415 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 85.598315 | 52.127406 | 33.470909 | 16/16 | 0 | 0 | 0 | 73 | 0 | 67 | 0 | 101 | 1370 | 110 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 78.969812 | 41.432906 | 37.536906 | 16/16 | 0 | 0 | 0 | 75 | 0 | 74 | 0 | 97 | 1428 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 33.096905 | 33.096905 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 546 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 35.469092 | 35.469092 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 546 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 105.264587 | 78.255327 | 27.00926 | 16/16 | 0 | 0 | 0 | 79 | 0 | 57 | 0 | 188 | 1857 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 132.51592 | 107.781417 | 24.734503 | 16/16 | 0 | 0 | 0 | 96 | 0 | 37 | 0 | 315 | 2208 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 129.413395 | 129.413395 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 845 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.151831 | 6.151831 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 613 | 0 | completed |
| legacy-goranov | 9.776215 | 9.776215 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 173 | 1210 | 0 | completed |
| legacy-bulaev | 14.290248 | 1.067885 | 13.222363 | 16/16 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 222 | 0 | 0 | 22 | 137 | 1073 | complete-epsilon |
## d4-crosspolytope-shuffled-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 114.872903 | 70.839077 | 44.033826 | 8/8 | 0 | 0 | 0 | 85 | 0 | 84 | 0 | 96 | 1148 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 42.462588 | 1.164896 | 41.297692 | 8/8 | 0 | 0 | 0 | 0 | 0 | 88 | 0 | 0 | 597 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 81.5891 | 42.994506 | 38.594594 | 8/8 | 0 | 0 | 0 | 80 | 0 | 80 | 0 | 96 | 1168 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 75.535188 | 42.883526 | 32.651662 | 8/8 | 0 | 0 | 0 | 85 | 0 | 84 | 0 | 96 | 1148 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 81.449904 | 48.79489 | 32.655014 | 8/8 | 0 | 0 | 0 | 85 | 0 | 80 | 0 | 101 | 1156 | 67 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 73.65483 | 39.807612 | 33.847218 | 8/8 | 0 | 0 | 0 | 88 | 0 | 84 | 0 | 99 | 1148 | 37 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 23.9133 | 23.9133 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 312 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 20.973228 | 20.973228 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 312 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 23.805743 | 23.805743 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 162.978033 | 136.361146 | 26.616887 | 8/8 | 0 | 0 | 0 | 202 | 0 | 78 | 0 | 363 | 2547 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 70.631506 | 70.631506 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 485 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.402148 | 3.402148 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 484 | 0 | completed |
| legacy-goranov | 8.674037 | 8.674037 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 184 | 976 | 0 | completed |
| legacy-bulaev | 7.205747 | 0.467383 | 6.738364 | 8/8 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 29 | 0 | 0 | 6 | 30 | 230 | complete-epsilon |
## d4-crosspolytope-vertices-first-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 73.203998 | 40.278905 | 32.925093 | 8/8 | 0 | 0 | 0 | 85 | 0 | 84 | 0 | 96 | 1141 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 21.544186 | 0.812263 | 20.731923 | 8/8 | 0 | 0 | 0 | 0 | 0 | 49 | 0 | 0 | 336 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 86.173395 | 50.990167 | 35.183228 | 8/8 | 0 | 0 | 0 | 83 | 0 | 83 | 0 | 96 | 1164 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 44.799854 | 25.43467 | 19.365184 | 8/8 | 0 | 0 | 0 | 47 | 0 | 47 | 0 | 57 | 656 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 82.739679 | 47.737272 | 35.002407 | 8/8 | 0 | 0 | 0 | 84 | 0 | 83 | 0 | 97 | 1140 | 29 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 77.096787 | 40.5735 | 36.523287 | 8/8 | 0 | 0 | 0 | 86 | 0 | 84 | 0 | 97 | 1141 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 29.172897 | 29.172897 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 313 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.142168 | 28.142168 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 313 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 27.696645 | 27.696645 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 169.382622 | 137.723276 | 31.659346 | 8/8 | 0 | 0 | 0 | 202 | 0 | 78 | 0 | 363 | 2547 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 68.874069 | 68.874069 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 472 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.178092 | 5.178092 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | completed |
| legacy-goranov | 8.017661 | 8.017661 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 3.427709 | 0.240047 | 3.187662 | 8/8 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 20 | 0 | 0 | 6 | 30 | 227 | complete-epsilon |
## d4-crosspolytope-vertices-last-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 82.519954 | 46.68524 | 35.834714 | 8/8 | 0 | 0 | 0 | 82 | 0 | 82 | 0 | 96 | 1128 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 43.595077 | 1.202401 | 42.392676 | 8/8 | 0 | 0 | 0 | 0 | 0 | 87 | 0 | 0 | 541 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 110.189292 | 62.984566 | 47.204726 | 8/8 | 0 | 0 | 0 | 82 | 0 | 82 | 0 | 96 | 1134 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 93.508349 | 57.405022 | 36.103327 | 8/8 | 0 | 0 | 0 | 80 | 0 | 80 | 0 | 95 | 1114 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 86.313496 | 46.385268 | 39.928228 | 8/8 | 0 | 0 | 0 | 85 | 0 | 82 | 0 | 99 | 1128 | 38 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 82.789964 | 45.740347 | 37.049617 | 8/8 | 0 | 0 | 0 | 84 | 0 | 82 | 0 | 98 | 1128 | 21 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.867203 | 24.867203 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 436 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 27.866291 | 27.866291 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 436 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 29.652852 | 29.652852 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 438 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 172.237975 | 141.518494 | 30.719481 | 8/8 | 0 | 0 | 0 | 202 | 0 | 78 | 0 | 363 | 2547 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 76.597276 | 76.597276 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.369112 | 3.369112 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 474 | 0 | completed |
| legacy-goranov | 11.089316 | 11.089316 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 4.283834 | 0.29613 | 3.987704 | 8/8 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 20 | 0 | 0 | 6 | 30 | 227 | complete-epsilon |
## d4-sphere-shuffled-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 93.919299 | 45.786303 | 48.132996 | 32/32 | 0 | 0 | 0 | 58 | 0 | 57 | 0 | 96 | 1539 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 63.925479 | 1.444963 | 62.480516 | 32/32 | 0 | 0 | 0 | 0 | 0 | 64 | 0 | 0 | 905 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 125.143737 | 56.007132 | 69.136605 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 96 | 1545 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 105.034876 | 48.625872 | 56.409004 | 32/32 | 0 | 0 | 0 | 58 | 0 | 57 | 0 | 96 | 1539 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 155.380679 | 107.332541 | 48.048138 | 32/32 | 0 | 0 | 0 | 117 | 0 | 57 | 0 | 187 | 1514 | 1179 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 184.621464 | 117.157715 | 67.463749 | 32/32 | 0 | 0 | 0 | 117 | 0 | 57 | 0 | 187 | 1514 | 1179 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 178.869339 | 118.457616 | 60.411723 | 32/32 | 0 | 0 | 0 | 109 | 1 | 53 | 0 | 179 | 1937 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 121.349078 | 74.395854 | 46.953224 | 32/32 | 0 | 0 | 0 | 109 | 1 | 53 | 0 | 179 | 1937 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 126.052175 | 76.630382 | 49.421793 | 32/32 | 0 | 0 | 0 | 110 | 0 | 54 | 0 | 182 | 2034 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 183.487369 | 133.37819 | 50.109179 | 32/32 | 0 | 0 | 0 | 123 | 0 | 49 | 0 | 341 | 2826 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 91.14587 | 91.14587 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.630179 | 5.630179 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 6.957458 | 6.957458 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 865 | 0 | completed |
| legacy-bulaev | 1.143734 | 1.143734 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-sphere-vertices-first-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 99.358531 | 49.812419 | 49.546112 | 32/32 | 0 | 0 | 0 | 53 | 0 | 53 | 0 | 96 | 1574 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 58.37429 | 0.954811 | 57.419479 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 954 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 97.932495 | 45.653743 | 52.278752 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 96 | 1534 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 105.458607 | 52.439459 | 53.019148 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 95 | 1595 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 99.64202 | 50.335536 | 49.306484 | 32/32 | 0 | 0 | 0 | 54 | 0 | 53 | 0 | 106 | 1566 | 133 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 91.577076 | 50.037032 | 41.540044 | 32/32 | 0 | 0 | 0 | 54 | 0 | 53 | 0 | 106 | 1566 | 133 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 124.020956 | 74.121793 | 49.899163 | 32/32 | 0 | 0 | 0 | 112 | 0 | 56 | 0 | 179 | 1984 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 127.237533 | 75.915128 | 51.322405 | 32/32 | 0 | 0 | 0 | 112 | 0 | 56 | 0 | 179 | 1984 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 117.736288 | 73.741085 | 43.995203 | 32/32 | 0 | 0 | 0 | 109 | 0 | 54 | 0 | 181 | 2015 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 179.372691 | 130.973596 | 48.399095 | 32/32 | 0 | 0 | 0 | 123 | 0 | 49 | 0 | 341 | 2826 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 81.657335 | 81.657335 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.43581 | 4.43581 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 12.552996 | 12.552996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 0.867089 | 0.867089 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-sphere-vertices-last-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 95.965602 | 42.299157 | 53.666445 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 96 | 1558 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 53.965928 | 1.600571 | 52.365357 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 912 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 95.668146 | 48.934435 | 46.733711 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 96 | 1534 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 89.407501 | 44.025095 | 45.382406 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 95 | 1567 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 152.060385 | 104.390163 | 47.670222 | 32/32 | 0 | 0 | 0 | 100 | 0 | 49 | 0 | 176 | 1377 | 1478 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 147.235974 | 101.962313 | 45.273661 | 32/32 | 0 | 0 | 0 | 100 | 0 | 49 | 0 | 175 | 1385 | 1463 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 136.430916 | 72.845918 | 63.584998 | 32/32 | 0 | 0 | 0 | 112 | 0 | 56 | 0 | 179 | 1983 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 138.206581 | 83.305677 | 54.900904 | 32/32 | 0 | 0 | 0 | 112 | 0 | 56 | 0 | 179 | 1983 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 127.386228 | 80.450185 | 46.936043 | 32/32 | 0 | 0 | 0 | 107 | 0 | 51 | 0 | 181 | 1976 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 167.50289 | 120.628936 | 46.873954 | 32/32 | 0 | 0 | 0 | 123 | 0 | 49 | 0 | 341 | 2826 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 97.65613 | 97.65613 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.519412 | 3.519412 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 7.699321 | 7.699321 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 1.143036 | 1.143036 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-affine-slice-shuffled-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 48.477808 | 30.451846 | 18.025962 | 4/4 | 0 | 0 | 0 | 57 | 0 | 56 | 0 | 96 | 572 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 24.2095 | 0.433091 | 23.776409 | 4/4 | 0 | 0 | 0 | 0 | 0 | 81 | 0 | 0 | 343 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 82.446341 | 48.090463 | 34.355878 | 4/4 | 0 | 0 | 0 | 63 | 0 | 63 | 0 | 96 | 573 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 127.962215 | 101.476282 | 26.485933 | 4/4 | 0 | 0 | 0 | 61 | 0 | 60 | 0 | 85 | 541 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 44.755294 | 30.145029 | 14.610265 | 4/4 | 0 | 0 | 0 | 50 | 0 | 48 | 0 | 96 | 514 | 15 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 46.6939 | 30.136089 | 16.557811 | 4/4 | 0 | 0 | 0 | 56 | 0 | 53 | 0 | 93 | 518 | 19 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 22.426571 | 22.426571 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 250 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.351763 | 29.351763 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 250 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 74.007811 | 58.737049 | 15.270762 | 4/4 | 0 | 0 | 0 | 90 | 0 | 41 | 0 | 156 | 704 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 54.890287 | 50.664772 | 4.225515 | 4/4 | 0 | 0 | 0 | 67 | 0 | 14 | 0 | 193 | 523 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 54.406771 | 54.406771 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 337 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.572981 | 3.572981 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 324 | 0 | completed |
| legacy-goranov | 2.225587 | 2.225587 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 336 | 0 | completed |
| legacy-bulaev | 0.180472 | 0.180472 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 197 | completed |
## d4-affine-slice-vertices-first-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 46.033404 | 29.715989 | 16.317415 | 4/4 | 0 | 0 | 0 | 51 | 0 | 51 | 0 | 96 | 533 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 12.864632 | 0.758345 | 12.106287 | 4/4 | 0 | 0 | 0 | 0 | 0 | 40 | 0 | 0 | 182 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 48.316122 | 32.260685 | 16.055437 | 4/4 | 0 | 0 | 0 | 48 | 0 | 48 | 0 | 96 | 521 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 22.618987 | 12.563333 | 10.055654 | 4/4 | 0 | 0 | 0 | 27 | 0 | 27 | 0 | 44 | 267 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 47.95434 | 29.478666 | 18.475674 | 4/4 | 0 | 0 | 0 | 52 | 0 | 51 | 0 | 97 | 533 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 52.145563 | 34.1914 | 17.954163 | 4/4 | 0 | 0 | 0 | 52 | 0 | 51 | 0 | 97 | 533 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 22.942355 | 22.942355 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 255 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.733451 | 28.733451 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 255 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 22.052218 | 22.052218 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 259 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 62.50943 | 57.97633 | 4.5331 | 4/4 | 0 | 0 | 0 | 67 | 0 | 14 | 0 | 193 | 523 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 53.262338 | 53.262338 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 285 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.028422 | 4.028422 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 328 | 0 | completed |
| legacy-goranov | 1.902777 | 1.902777 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 287 | 0 | completed |
| legacy-bulaev | 0.432183 | 0.432183 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 197 | completed |
## d4-affine-slice-vertices-last-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 56.172587 | 32.65201 | 23.520577 | 4/4 | 0 | 0 | 0 | 49 | 0 | 49 | 0 | 96 | 538 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 28.8357 | 0.686408 | 28.149292 | 4/4 | 0 | 0 | 0 | 0 | 0 | 81 | 0 | 0 | 363 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 59.553363 | 35.481802 | 24.071561 | 4/4 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 96 | 597 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 49.422491 | 33.308037 | 16.114454 | 4/4 | 0 | 0 | 0 | 47 | 0 | 47 | 0 | 85 | 477 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 47.459858 | 32.317048 | 15.14281 | 4/4 | 0 | 0 | 0 | 50 | 0 | 49 | 0 | 97 | 538 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 48.094373 | 32.526504 | 15.567869 | 4/4 | 0 | 0 | 0 | 50 | 0 | 49 | 0 | 97 | 538 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 23.524768 | 23.524768 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 271 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.433906 | 21.433906 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 271 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 61.881899 | 49.526975 | 12.354924 | 4/4 | 0 | 0 | 0 | 72 | 0 | 33 | 0 | 149 | 627 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 62.538135 | 56.604771 | 5.933364 | 4/4 | 0 | 0 | 0 | 67 | 0 | 14 | 0 | 193 | 523 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 58.11357 | 58.11357 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 342 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.488892 | 2.488892 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 318 | 0 | completed |
| legacy-goranov | 2.099243 | 2.099243 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 363 | 0 | completed |
| legacy-bulaev | 0.465497 | 0.465497 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 13 | 196 | completed |
## d4-ill-conditioned-simplex-shuffled-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 68.600009 | 37.923621 | 30.676388 | 5/5 | 0 | 0 | 0 | 85 | 0 | 85 | 0 | 96 | 1333 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 34.524476 | 1.280694 | 33.243782 | 5/5 | 0 | 0 | 0 | 0 | 1 | 91 | 0 | 0 | 688 | 5 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 70.679766 | 37.457006 | 33.22276 | 5/5 | 0 | 0 | 0 | 84 | 1 | 84 | 0 | 96 | 1241 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 81.051454 | 47.022368 | 34.029086 | 5/5 | 0 | 0 | 0 | 85 | 0 | 85 | 0 | 96 | 1333 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 92.661374 | 52.456571 | 40.204803 | 5/5 | 0 | 0 | 0 | 86 | 2 | 85 | 0 | 96 | 1304 | 41 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 152.81489 | 102.581044 | 50.233846 | 5/5 | 0 | 0 | 0 | 86 | 2 | 85 | 0 | 96 | 1304 | 43 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 26.809581 | 26.809581 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.137628 | 28.137628 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 128.885178 | 93.254822 | 35.630356 | 5/5 | 0 | 0 | 0 | 120 | 0 | 84 | 0 | 187 | 1916 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 167.638312 | 143.276068 | 24.362244 | 5/5 | 0 | 0 | 0 | 170 | 0 | 75 | 0 | 353 | 2588 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 60.580322 | 60.580322 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 389 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.815544 | 2.815544 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 386 | 0 | completed |
| legacy-goranov | 6.133392 | 6.133392 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 717 | 0 | completed |
| legacy-bulaev | 4.099241 | 0.281813 | 3.817428 | 5/5 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 12 | 0 | 0 | 2 | 10 | 142 | complete-epsilon |
## d4-ill-conditioned-simplex-vertices-first-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 73.569622 | 40.707317 | 32.862305 | 5/5 | 0 | 0 | 0 | 86 | 0 | 86 | 0 | 96 | 1299 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 2.138774 | 2.138774 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 79.346259 | 45.478578 | 33.867681 | 5/5 | 0 | 0 | 0 | 87 | 0 | 87 | 0 | 96 | 1325 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 3.273289 | 3.273289 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 4 | 5 | 0 | 0 | 0 | 0 | complete |
| a43-order | 75.522057 | 43.785676 | 31.736381 | 5/5 | 0 | 0 | 0 | 87 | 0 | 86 | 0 | 97 | 1299 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 73.898506 | 40.057924 | 33.840582 | 5/5 | 0 | 0 | 0 | 87 | 0 | 86 | 0 | 97 | 1299 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 29.506882 | 29.506882 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.2653 | 28.2653 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 121.009435 | 84.858616 | 36.150819 | 5/5 | 0 | 0 | 0 | 115 | 0 | 82 | 0 | 183 | 1926 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 244.102819 | 204.999356 | 39.103463 | 5/5 | 0 | 0 | 0 | 170 | 0 | 75 | 0 | 353 | 2588 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 64.157214 | 64.157214 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.061806 | 4.061806 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 385 | 0 | completed |
| legacy-goranov | 6.555936 | 6.555936 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 177 | 727 | 0 | completed |
| legacy-bulaev | 0.176421 | 0.176421 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
## d4-ill-conditioned-simplex-vertices-last-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 71.816096 | 40.876194 | 30.939902 | 5/5 | 0 | 0 | 0 | 87 | 0 | 87 | 0 | 96 | 1273 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 36.373755 | 1.031358 | 35.342397 | 5/5 | 0 | 0 | 0 | 0 | 0 | 91 | 0 | 0 | 624 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 74.835788 | 41.436887 | 33.398901 | 5/5 | 0 | 0 | 0 | 87 | 0 | 87 | 0 | 96 | 1325 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 83.33983 | 47.205144 | 36.134686 | 5/5 | 0 | 0 | 0 | 87 | 0 | 87 | 0 | 96 | 1273 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 89.251473 | 50.424305 | 38.827168 | 5/5 | 0 | 0 | 0 | 86 | 0 | 84 | 0 | 96 | 1262 | 26 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 162.451351 | 77.012696 | 85.438655 | 5/5 | 0 | 0 | 0 | 92 | 0 | 87 | 0 | 101 | 1273 | 89 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 53.512303 | 53.512303 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 38.504009 | 38.504009 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 136.266228 | 99.120159 | 37.146069 | 5/5 | 0 | 0 | 0 | 116 | 0 | 83 | 0 | 186 | 1863 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 162.093479 | 134.708539 | 27.38494 | 5/5 | 0 | 0 | 0 | 170 | 0 | 75 | 0 | 353 | 2588 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 64.88874 | 64.88874 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 387 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.825669 | 3.825669 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 397 | 0 | completed |
| legacy-goranov | 8.260572 | 8.260572 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 733 | 0 | completed |
| legacy-bulaev | 2.227264 | 0.190879 | 2.036385 | 5/5 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 12 | 0 | 0 | 3 | 16 | 186 | complete-epsilon |
## d5-simplex-shuffled-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 82.921755 | 46.89742 | 36.024335 | 6/6 | 0 | 0 | 0 | 87 | 0 | 87 | 0 | 96 | 1804 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 38.646277 | 1.874492 | 36.771785 | 6/6 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 840 | 23 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 82.076246 | 42.691809 | 39.384437 | 6/6 | 0 | 0 | 0 | 86 | 0 | 85 | 0 | 96 | 1811 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 88.512473 | 48.017477 | 40.494996 | 6/6 | 0 | 0 | 0 | 89 | 0 | 88 | 0 | 95 | 1773 | 23 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 100.92837 | 64.72964 | 36.19873 | 6/6 | 0 | 0 | 0 | 92 | 0 | 87 | 0 | 101 | 1804 | 68 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 102.155914 | 56.443854 | 45.71206 | 6/6 | 0 | 0 | 0 | 91 | 0 | 87 | 0 | 100 | 1804 | 62 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 30.695315 | 30.695315 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.753847 | 26.753847 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 109.761297 | 76.370288 | 33.391009 | 6/6 | 0 | 0 | 0 | 138 | 0 | 84 | 0 | 187 | 2579 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 210.376217 | 147.863714 | 62.512503 | 6/6 | 0 | 0 | 0 | 127 | 0 | 74 | 0 | 346 | 3170 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 84.981747 | 84.981747 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 595 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.066903 | 6.066903 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 578 | 0 | completed |
| legacy-goranov | 9.158392 | 9.158392 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1046 | 0 | completed |
| legacy-bulaev | 3.272452 | 0.235159 | 3.037293 | 6/6 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 24 | 0 | 0 | 3 | 19 | 171 | complete-epsilon |
## d5-simplex-vertices-first-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 99.534811 | 58.853825 | 40.680986 | 6/6 | 0 | 0 | 0 | 89 | 0 | 88 | 0 | 96 | 1770 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 1.252758 | 1.252758 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 84.182264 | 43.048702 | 41.133562 | 6/6 | 0 | 0 | 0 | 88 | 0 | 87 | 0 | 96 | 1803 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 2.555522 | 2.555522 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 5 | 6 | 0 | 0 | 0 | 0 | complete |
| a43-order | 86.10851 | 50.437855 | 35.670655 | 6/6 | 0 | 0 | 0 | 90 | 0 | 88 | 0 | 97 | 1770 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 84.605437 | 48.441488 | 36.163949 | 6/6 | 0 | 0 | 0 | 90 | 0 | 88 | 0 | 97 | 1770 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 27.140562 | 27.140562 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.388227 | 22.388227 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 26.355118 | 26.355118 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 485 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 249.337062 | 183.115806 | 66.221256 | 6/6 | 0 | 0 | 0 | 127 | 0 | 74 | 0 | 346 | 3170 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 109.849997 | 109.849997 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 570 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.683817 | 6.683817 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 6.15602 | 6.15602 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 712 | 0 | completed |
| legacy-bulaev | 0.273502 | 0.273502 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
## d5-simplex-vertices-last-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 78.193447 | 42.863412 | 35.330035 | 6/6 | 0 | 0 | 0 | 86 | 0 | 85 | 0 | 96 | 1804 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 37.64069 | 1.620546 | 36.020144 | 6/6 | 0 | 0 | 0 | 0 | 0 | 88 | 0 | 0 | 852 | 14 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 82.563115 | 44.789446 | 37.773669 | 6/6 | 0 | 0 | 0 | 90 | 0 | 89 | 0 | 96 | 1827 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 75.14442 | 41.658635 | 33.485785 | 6/6 | 0 | 0 | 0 | 84 | 0 | 84 | 0 | 94 | 1821 | 14 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 84.763281 | 47.172877 | 37.590404 | 6/6 | 0 | 0 | 0 | 87 | 0 | 85 | 0 | 97 | 1804 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 85.87789 | 46.201722 | 39.676168 | 6/6 | 0 | 0 | 0 | 87 | 0 | 85 | 0 | 97 | 1804 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 28.133437 | 28.133437 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 430 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.237577 | 23.237577 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 430 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 128.299202 | 89.767606 | 38.531596 | 6/6 | 0 | 0 | 0 | 135 | 0 | 85 | 0 | 187 | 2558 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 170.847904 | 136.559843 | 34.288061 | 6/6 | 0 | 0 | 0 | 127 | 0 | 74 | 0 | 346 | 3170 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 86.169412 | 86.169412 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 580 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.405776 | 6.405776 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 587 | 0 | completed |
| legacy-goranov | 8.658113 | 8.658113 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 158 | 1058 | 0 | completed |
| legacy-bulaev | 5.567182 | 0.434348 | 5.132834 | 6/6 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 26 | 0 | 0 | 3 | 19 | 192 | complete-epsilon |
## d5-cube-shuffled-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 84.563254 | 38.20711 | 46.356144 | 32/32 | 0 | 0 | 0 | 50 | 0 | 49 | 0 | 96 | 1927 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 50.914247 | 1.205195 | 49.709052 | 32/32 | 0 | 0 | 0 | 0 | 0 | 64 | 0 | 0 | 1241 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 74.339839 | 38.246011 | 36.093828 | 32/32 | 0 | 0 | 0 | 31 | 0 | 30 | 0 | 96 | 1630 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 84.287517 | 40.061417 | 44.2261 | 32/32 | 0 | 0 | 0 | 50 | 0 | 49 | 0 | 96 | 1927 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 85.315801 | 39.585303 | 45.730498 | 32/32 | 0 | 0 | 0 | 52 | 0 | 49 | 0 | 98 | 1927 | 14 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 83.518275 | 38.871517 | 44.646758 | 32/32 | 0 | 0 | 0 | 52 | 0 | 49 | 0 | 98 | 1927 | 27 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 37.830801 | 37.830801 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 894 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 40.821718 | 40.821718 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 894 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 107.994922 | 70.639467 | 37.355455 | 32/32 | 0 | 0 | 0 | 67 | 0 | 41 | 0 | 176 | 2362 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 162.310129 | 125.737533 | 36.572596 | 32/32 | 0 | 0 | 0 | 58 | 0 | 32 | 0 | 332 | 3069 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 142.293599 | 142.293599 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 840 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.885451 | 6.885451 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 740 | 0 | completed |
| legacy-goranov | 10.943905 | 10.943905 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 1113 | 0 | completed |
| legacy-bulaev | 2.845366 | 2.845366 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | 257 | 1580 | completed |
## d5-cube-vertices-first-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 87.812236 | 40.74545 | 47.066786 | 32/32 | 0 | 0 | 0 | 46 | 0 | 46 | 0 | 96 | 1902 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 59.539325 | 1.370371 | 58.168954 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 1226 | 20 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 89.869785 | 40.559601 | 49.310184 | 32/32 | 0 | 0 | 0 | 53 | 0 | 53 | 0 | 96 | 1989 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 92.801684 | 44.816195 | 47.985489 | 32/32 | 0 | 0 | 0 | 50 | 0 | 49 | 0 | 95 | 1902 | 20 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 84.707896 | 38.117711 | 46.590185 | 32/32 | 0 | 0 | 0 | 46 | 0 | 45 | 0 | 95 | 1796 | 17 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 89.428104 | 45.761509 | 43.666595 | 32/32 | 0 | 0 | 0 | 46 | 0 | 45 | 0 | 95 | 1796 | 44 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 41.933185 | 41.933185 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 855 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 38.706062 | 38.706062 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 855 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 43.483609 | 43.483609 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127 | 862 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 164.450718 | 121.253881 | 43.196837 | 32/32 | 0 | 0 | 0 | 58 | 0 | 32 | 0 | 332 | 3069 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 85.531125 | 85.531125 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 593 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.11083 | 9.11083 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 702 | 0 | completed |
| legacy-goranov | 5.876163 | 5.876163 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127 | 1007 | 0 | completed |
| legacy-bulaev | 30.796446 | 6.171246 | 24.6252 | 32/32 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 600 | 0 | 0 | 53 | 396 | 1897 | complete-epsilon |
## d5-cube-vertices-last-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 76.865678 | 38.184132 | 38.681546 | 32/32 | 0 | 0 | 0 | 46 | 0 | 46 | 0 | 96 | 1816 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 52.998055 | 1.631301 | 51.366754 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 1205 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 87.783461 | 40.820041 | 46.96342 | 32/32 | 0 | 0 | 0 | 55 | 0 | 54 | 0 | 96 | 1970 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 81.228503 | 37.576645 | 43.651858 | 32/32 | 0 | 0 | 0 | 49 | 0 | 49 | 0 | 95 | 1832 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 85.871815 | 40.074128 | 45.797687 | 32/32 | 0 | 0 | 0 | 50 | 0 | 49 | 0 | 97 | 1843 | 45 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 85.496343 | 44.686289 | 40.810054 | 32/32 | 0 | 0 | 0 | 47 | 0 | 45 | 0 | 98 | 1819 | 115 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 77.169281 | 47.614558 | 29.554723 | 32/32 | 0 | 0 | 0 | 15 | 0 | 2 | 0 | 136 | 1544 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 80.15978 | 52.51391 | 27.64587 | 32/32 | 0 | 0 | 0 | 15 | 0 | 2 | 0 | 136 | 1544 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 117.527527 | 72.930216 | 44.597311 | 32/32 | 0 | 0 | 0 | 59 | 0 | 50 | 0 | 189 | 2655 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 150.27117 | 114.648357 | 35.622813 | 32/32 | 0 | 0 | 0 | 58 | 0 | 32 | 0 | 332 | 3069 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 178.580818 | 178.580818 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1078 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.218041 | 5.218041 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 704 | 0 | completed |
| legacy-goranov | 14.874686 | 14.874686 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1410 | 0 | completed |
| legacy-bulaev | 28.794911 | 2.6049 | 26.190011 | 32/32 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 608 | 0 | 0 | 34 | 283 | 2091 | complete-epsilon |
## d5-crosspolytope-shuffled-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 77.398992 | 43.446732 | 33.95226 | 10/10 | 0 | 0 | 0 | 81 | 0 | 81 | 0 | 96 | 1258 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 37.942338 | 1.362619 | 36.579719 | 10/10 | 0 | 0 | 0 | 0 | 0 | 85 | 0 | 0 | 650 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 74.789064 | 42.58104 | 32.208024 | 10/10 | 0 | 0 | 0 | 79 | 0 | 79 | 0 | 96 | 1175 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 76.320212 | 40.319763 | 36.000449 | 10/10 | 0 | 0 | 0 | 81 | 0 | 81 | 0 | 95 | 1242 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 76.686602 | 43.710176 | 32.976426 | 10/10 | 0 | 0 | 0 | 85 | 0 | 81 | 0 | 100 | 1258 | 30 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 73.216219 | 42.820318 | 30.395901 | 10/10 | 0 | 0 | 0 | 82 | 0 | 81 | 0 | 97 | 1258 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.976365 | 24.976365 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 318 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.867486 | 21.867486 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 318 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 26.178627 | 26.178627 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 320 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 159.127844 | 130.500763 | 28.627081 | 10/10 | 0 | 0 | 0 | 163 | 0 | 69 | 0 | 351 | 2453 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 87.720534 | 87.720534 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 591 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.284392 | 4.284392 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 577 | 0 | completed |
| legacy-goranov | 10.619768 | 10.619768 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1176 | 0 | completed |
| legacy-bulaev | 0.812822 | 0.812822 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 312 | completed |
## d5-crosspolytope-vertices-first-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 82.469736 | 47.539967 | 34.929769 | 10/10 | 0 | 0 | 0 | 79 | 0 | 79 | 0 | 96 | 1182 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 23.351978 | 0.584298 | 22.76768 | 10/10 | 0 | 0 | 0 | 0 | 0 | 49 | 0 | 0 | 379 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 84.084556 | 45.237064 | 38.847492 | 10/10 | 0 | 0 | 0 | 80 | 0 | 80 | 0 | 96 | 1183 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 44.802018 | 24.175137 | 20.626881 | 10/10 | 0 | 0 | 0 | 47 | 0 | 47 | 0 | 59 | 705 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 77.189815 | 44.040879 | 33.148936 | 10/10 | 0 | 0 | 0 | 80 | 0 | 79 | 0 | 98 | 1178 | 30 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 77.420014 | 44.006725 | 33.413289 | 10/10 | 0 | 0 | 0 | 80 | 0 | 79 | 0 | 98 | 1178 | 38 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 23.771869 | 23.771869 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 566 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 30.921114 | 30.921114 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 566 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 40.371306 | 40.371306 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 569 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 204.918825 | 171.037804 | 33.881021 | 10/10 | 0 | 0 | 0 | 163 | 0 | 69 | 0 | 351 | 2453 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 86.37796 | 86.37796 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 564 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.834048 | 6.834048 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 12.252815 | 12.252815 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 13.10887 | 0.9553 | 12.15357 | 10/10 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 23 | 0 | 0 | 8 | 48 | 293 | complete-epsilon |
## d5-crosspolytope-vertices-last-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 77.395221 | 43.28847 | 34.106751 | 10/10 | 0 | 0 | 0 | 82 | 0 | 82 | 0 | 96 | 1217 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 34.174916 | 0.861781 | 33.313135 | 10/10 | 0 | 0 | 0 | 0 | 0 | 85 | 0 | 0 | 596 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 72.007393 | 37.681827 | 34.325566 | 10/10 | 0 | 0 | 0 | 81 | 0 | 81 | 0 | 96 | 1190 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 73.470515 | 43.279041 | 30.191474 | 10/10 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 95 | 1203 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 73.208887 | 40.311242 | 32.897645 | 10/10 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 97 | 1217 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 78.170746 | 45.146408 | 33.024338 | 10/10 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 97 | 1217 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 22.116333 | 22.116333 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 379 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.88054 | 26.88054 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 379 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 23.180655 | 23.180655 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 106 | 382 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 157.189934 | 125.959211 | 31.230723 | 10/10 | 0 | 0 | 0 | 163 | 0 | 69 | 0 | 351 | 2453 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 131.303807 | 131.303807 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 585 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.769097 | 4.769097 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 569 | 0 | completed |
| legacy-goranov | 13.998169 | 13.998169 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 4.233128 | 0.405852 | 3.827276 | 10/10 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 23 | 0 | 0 | 8 | 48 | 293 | complete-epsilon |
## d5-sphere-shuffled-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 103.476558 | 49.63921 | 53.837348 | 32/32 | 0 | 0 | 0 | 60 | 0 | 59 | 0 | 96 | 1757 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 62.431277 | 0.964939 | 61.466338 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 1074 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 107.567138 | 48.912014 | 58.655124 | 32/32 | 0 | 0 | 0 | 60 | 0 | 60 | 0 | 96 | 1795 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 108.013218 | 50.466768 | 57.54645 | 32/32 | 0 | 0 | 0 | 56 | 0 | 56 | 0 | 95 | 1768 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 103.427529 | 50.834627 | 52.592902 | 32/32 | 0 | 0 | 0 | 62 | 0 | 59 | 0 | 100 | 1757 | 68 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 111.222952 | 55.916127 | 55.306825 | 32/32 | 0 | 0 | 0 | 62 | 0 | 59 | 0 | 100 | 1757 | 68 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 119.961453 | 71.605801 | 48.355652 | 32/32 | 0 | 0 | 0 | 104 | 0 | 51 | 0 | 175 | 2195 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 129.050002 | 74.423579 | 54.626423 | 32/32 | 0 | 0 | 0 | 104 | 0 | 51 | 0 | 175 | 2195 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 149.336962 | 87.574494 | 61.762468 | 32/32 | 0 | 0 | 0 | 119 | 0 | 58 | 0 | 186 | 2310 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 187.69465 | 143.081625 | 44.613025 | 32/32 | 0 | 0 | 0 | 116 | 0 | 47 | 0 | 340 | 3027 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 116.586613 | 116.586613 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 621 | 0 | 0 | 0 | completed |
| legacy-shorikov | 12.646305 | 12.646305 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 14.600906 | 14.600906 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.797177 | 0.797177 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-sphere-vertices-first-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 105.976206 | 39.084675 | 66.891531 | 32/32 | 0 | 0 | 0 | 62 | 1 | 62 | 0 | 96 | 2074 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 58.199264 | 1.425197 | 56.774067 | 32/32 | 0 | 0 | 0 | 0 | 1 | 62 | 0 | 0 | 1084 | 7 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 100.337366 | 45.662332 | 54.675034 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 96 | 1764 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 122.128722 | 52.254377 | 69.874345 | 32/32 | 0 | 0 | 0 | 61 | 0 | 60 | 0 | 94 | 1756 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 176.810949 | 82.952694 | 93.858255 | 32/32 | 0 | 0 | 0 | 63 | 1 | 62 | 0 | 113 | 2069 | 249 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 133.336421 | 64.955578 | 68.380843 | 32/32 | 0 | 0 | 0 | 63 | 1 | 62 | 0 | 113 | 2069 | 252 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 127.64848 | 77.914705 | 49.733775 | 32/32 | 0 | 0 | 0 | 115 | 0 | 57 | 0 | 180 | 2430 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 187.673697 | 86.362943 | 101.310754 | 32/32 | 0 | 0 | 0 | 115 | 0 | 57 | 0 | 180 | 2430 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 129.163355 | 80.266637 | 48.896718 | 32/32 | 0 | 0 | 0 | 106 | 0 | 50 | 0 | 181 | 2254 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 175.921441 | 131.933642 | 43.987799 | 32/32 | 0 | 0 | 0 | 116 | 0 | 47 | 0 | 340 | 3027 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 89.485373 | 89.485373 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 620 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.504743 | 5.504743 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 10.811554 | 10.811554 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.717069 | 0.717069 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-sphere-vertices-last-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 88.49124 | 43.151788 | 45.339452 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 96 | 1652 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 53.0225 | 1.514316 | 51.508184 | 32/32 | 0 | 0 | 0 | 0 | 0 | 61 | 0 | 0 | 1001 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 93.245391 | 43.667642 | 49.577749 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 96 | 1764 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 89.364475 | 42.374795 | 46.98968 | 32/32 | 0 | 0 | 0 | 56 | 0 | 55 | 0 | 93 | 1672 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 116.507064 | 54.823727 | 61.683337 | 32/32 | 0 | 0 | 0 | 64 | 0 | 57 | 0 | 100 | 1719 | 117 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 102.817735 | 50.353344 | 52.464391 | 32/32 | 0 | 0 | 0 | 62 | 0 | 56 | 0 | 96 | 1675 | 109 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 133.198203 | 80.930277 | 52.267926 | 32/32 | 0 | 0 | 0 | 115 | 0 | 57 | 0 | 180 | 2430 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 125.975623 | 75.299818 | 50.675805 | 32/32 | 0 | 0 | 0 | 115 | 0 | 57 | 0 | 180 | 2430 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 114.427515 | 71.134855 | 43.29266 | 32/32 | 0 | 0 | 0 | 96 | 0 | 45 | 0 | 177 | 2152 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 175.865148 | 131.437903 | 44.427245 | 32/32 | 0 | 0 | 0 | 116 | 0 | 47 | 0 | 340 | 3027 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 108.421306 | 108.421306 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 621 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.385521 | 7.385521 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 644 | 0 | completed |
| legacy-goranov | 8.525343 | 8.525343 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 1.293755 | 1.293755 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-affine-slice-shuffled-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 69.36778 | 37.522028 | 31.845752 | 8/8 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 96 | 1073 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 33.336183 | 0.476323 | 32.85986 | 8/8 | 0 | 0 | 0 | 0 | 0 | 86 | 0 | 0 | 620 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 70.958434 | 37.015323 | 33.943111 | 8/8 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 96 | 1042 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 66.740112 | 37.425227 | 29.314885 | 8/8 | 0 | 0 | 0 | 73 | 0 | 73 | 0 | 94 | 1029 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 65.853817 | 36.088869 | 29.764948 | 8/8 | 0 | 0 | 0 | 79 | 0 | 78 | 0 | 97 | 1073 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 67.083666 | 36.22101 | 30.862656 | 8/8 | 0 | 0 | 0 | 79 | 0 | 78 | 0 | 97 | 1073 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 31.963716 | 31.963716 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 382 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 31.211727 | 31.211727 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 382 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 164.399592 | 129.579754 | 34.819838 | 8/8 | 0 | 0 | 0 | 117 | 0 | 69 | 0 | 176 | 1438 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 113.533745 | 94.341003 | 19.192742 | 8/8 | 0 | 0 | 0 | 172 | 0 | 46 | 0 | 294 | 1604 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 80.959261 | 80.959261 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 535 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.642682 | 4.642682 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 440 | 0 | completed |
| legacy-goranov | 3.569838 | 3.569838 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 573 | 0 | completed |
| legacy-bulaev | 8.709168 | 0.494831 | 8.214337 | 8/8 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 80 | 0 | 0 | 12 | 55 | 490 | complete-epsilon |
## d5-affine-slice-vertices-first-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 62.324136 | 34.110591 | 28.213545 | 8/8 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 96 | 1028 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 25.336749 | 0.710782 | 24.625967 | 8/8 | 0 | 0 | 0 | 0 | 0 | 65 | 0 | 0 | 452 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 65.709173 | 35.241265 | 30.467908 | 8/8 | 0 | 0 | 0 | 79 | 0 | 78 | 0 | 96 | 1055 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 50.907752 | 29.287787 | 21.619965 | 8/8 | 0 | 0 | 0 | 54 | 0 | 54 | 0 | 73 | 722 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 65.344038 | 37.901549 | 27.442489 | 8/8 | 0 | 0 | 0 | 72 | 0 | 71 | 0 | 94 | 1016 | 18 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 67.1746 | 39.495695 | 27.678905 | 8/8 | 0 | 0 | 0 | 72 | 0 | 71 | 0 | 94 | 1016 | 20 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 28.097888 | 28.097888 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 372 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 27.023646 | 27.023646 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 372 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 25.085528 | 25.085528 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 399 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 114.50015 | 95.273115 | 19.227035 | 8/8 | 0 | 0 | 0 | 172 | 0 | 46 | 0 | 294 | 1604 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 62.105741 | 62.105741 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 381 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.023881 | 4.023881 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 423 | 0 | completed |
| legacy-goranov | 2.516061 | 2.516061 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 407 | 0 | completed |
| legacy-bulaev | 7.82783 | 1.374003 | 6.453827 | 8/8 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 65 | 0 | 0 | 18 | 79 | 600 | complete-epsilon |
## d5-affine-slice-vertices-last-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 68.185844 | 37.261727 | 30.924117 | 8/8 | 0 | 0 | 0 | 77 | 0 | 77 | 0 | 96 | 1074 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 35.295673 | 0.407389 | 34.888284 | 8/8 | 0 | 0 | 0 | 0 | 0 | 87 | 0 | 0 | 602 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 65.775244 | 35.310408 | 30.464836 | 8/8 | 0 | 0 | 0 | 76 | 0 | 76 | 0 | 96 | 1005 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 64.625224 | 34.776815 | 29.848409 | 8/8 | 0 | 0 | 0 | 77 | 0 | 77 | 0 | 95 | 1068 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 65.214621 | 34.799514 | 30.415107 | 8/8 | 0 | 0 | 0 | 78 | 0 | 77 | 0 | 97 | 1074 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 63.881546 | 34.391357 | 29.490189 | 8/8 | 0 | 0 | 0 | 79 | 0 | 77 | 0 | 98 | 1074 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.379704 | 24.379704 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 375 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.019805 | 26.019805 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 375 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 85.778993 | 58.344396 | 27.434597 | 8/8 | 0 | 0 | 0 | 116 | 0 | 70 | 0 | 178 | 1431 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 111.38233 | 90.851902 | 20.530428 | 8/8 | 0 | 0 | 0 | 172 | 0 | 46 | 0 | 294 | 1604 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 89.571767 | 89.571767 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 561 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.337403 | 4.337403 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 417 | 0 | completed |
| legacy-goranov | 3.848159 | 3.848159 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 128 | 626 | 0 | completed |
| legacy-bulaev | 9.189821 | 2.080037 | 7.109784 | 8/8 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 65 | 0 | 0 | 14 | 65 | 591 | complete-epsilon |
## d5-ill-conditioned-simplex-shuffled-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 93.075536 | 47.210871 | 45.864665 | 6/6 | 0 | 0 | 0 | 88 | 0 | 87 | 0 | 96 | 1765 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 50.970399 | 1.681168 | 49.289231 | 6/6 | 0 | 0 | 0 | 0 | 1 | 90 | 0 | 0 | 871 | 18 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 166.041999 | 82.418472 | 83.623527 | 6/6 | 0 | 0 | 0 | 87 | 0 | 86 | 0 | 96 | 1768 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 245.852914 | 118.196682 | 127.656232 | 6/6 | 0 | 0 | 0 | 88 | 0 | 87 | 0 | 96 | 1765 | 18 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 121.389932 | 69.1028 | 52.287132 | 6/6 | 0 | 0 | 0 | 89 | 0 | 87 | 0 | 97 | 1765 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 103.239233 | 63.495389 | 39.743844 | 6/6 | 0 | 0 | 0 | 89 | 0 | 87 | 0 | 97 | 1765 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 134.661672 | 86.131695 | 48.529977 | 6/6 | 0 | 0 | 0 | 149 | 0 | 73 | 0 | 172 | 2287 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 262.294857 | 210.62045 | 51.674407 | 6/6 | 0 | 0 | 0 | 149 | 0 | 73 | 0 | 172 | 2287 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 144.339132 | 102.386322 | 41.95281 | 6/6 | 0 | 0 | 0 | 108 | 0 | 85 | 0 | 186 | 2494 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 201.567101 | 161.531596 | 40.035505 | 6/6 | 0 | 0 | 0 | 146 | 0 | 79 | 0 | 358 | 3293 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 70.412129 | 70.412129 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 436 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.863105 | 3.863105 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 432 | 0 | completed |
| legacy-goranov | 7.83698 | 7.83698 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 789 | 0 | completed |
| legacy-bulaev | 0.357382 | 0.357382 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 18 | 185 | completed |
## d5-ill-conditioned-simplex-vertices-first-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 86.608438 | 44.536827 | 42.071611 | 6/6 | 0 | 0 | 0 | 88 | 0 | 87 | 0 | 96 | 1835 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 2.427431 | 2.427431 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 100.589355 | 58.001052 | 42.588303 | 6/6 | 0 | 0 | 0 | 88 | 0 | 87 | 0 | 96 | 1769 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 5.522832 | 5.522832 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 5 | 6 | 0 | 0 | 0 | 0 | complete |
| a43-order | 86.420353 | 48.146265 | 38.274088 | 6/6 | 0 | 0 | 0 | 89 | 0 | 87 | 0 | 97 | 1835 | 12 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 84.428525 | 47.770584 | 36.657941 | 6/6 | 0 | 0 | 0 | 89 | 0 | 87 | 0 | 97 | 1835 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 193.046507 | 157.930818 | 35.115689 | 6/6 | 0 | 0 | 0 | 148 | 0 | 74 | 0 | 170 | 2296 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 104.228546 | 71.33614 | 32.892406 | 6/6 | 0 | 0 | 0 | 148 | 0 | 74 | 0 | 170 | 2296 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 128.854024 | 81.842344 | 47.01168 | 6/6 | 0 | 0 | 0 | 102 | 0 | 79 | 0 | 181 | 2416 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 220.804123 | 179.887142 | 40.916981 | 6/6 | 0 | 0 | 0 | 146 | 0 | 79 | 0 | 358 | 3293 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 78.493137 | 78.493137 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 423 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.600568 | 3.600568 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 430 | 0 | completed |
| legacy-goranov | 9.03973 | 9.03973 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 784 | 0 | completed |
| legacy-bulaev | 0.188155 | 0.188155 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
## d5-ill-conditioned-simplex-vertices-last-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 84.682053 | 48.221695 | 36.460358 | 6/6 | 0 | 0 | 0 | 88 | 0 | 88 | 0 | 96 | 1777 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 60.798437 | 0.961097 | 59.83734 | 6/6 | 0 | 0 | 0 | 0 | 1 | 89 | 0 | 0 | 852 | 7 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 120.110914 | 79.563048 | 40.547866 | 6/6 | 0 | 0 | 0 | 88 | 0 | 87 | 0 | 96 | 1769 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 89.129735 | 51.104356 | 38.025379 | 6/6 | 0 | 0 | 0 | 86 | 0 | 86 | 0 | 95 | 1735 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 97.261937 | 62.990779 | 34.271158 | 6/6 | 0 | 0 | 0 | 97 | 0 | 81 | 0 | 111 | 1678 | 421 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 98.730367 | 65.125014 | 33.605353 | 6/6 | 0 | 0 | 0 | 97 | 0 | 81 | 0 | 111 | 1678 | 433 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 157.268155 | 108.607573 | 48.660582 | 6/6 | 0 | 0 | 0 | 148 | 0 | 74 | 0 | 170 | 2296 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 111.56762 | 83.403104 | 28.164516 | 6/6 | 0 | 0 | 0 | 148 | 0 | 74 | 0 | 170 | 2296 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 125.59163 | 89.524972 | 36.066658 | 6/6 | 0 | 0 | 0 | 110 | 1 | 87 | 0 | 188 | 2589 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| recursive | 203.513249 | 166.525653 | 36.987596 | 6/6 | 0 | 0 | 0 | 146 | 0 | 79 | 0 | 358 | 3293 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 73.276701 | 73.276701 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 431 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.734246 | 3.734246 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 437 | 0 | completed |
| legacy-goranov | 10.401301 | 10.401301 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 798 | 0 | completed |
| legacy-bulaev | 5.254918 | 0.922893 | 4.332025 | 6/6 | 0 | 0 | 0 | 0 | 1 | 6 | 0 | 0 | 59 | 0 | 0 | 12 | 57 | 540 | incomplete-epsilon |
## d6-simplex-shuffled-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 96.209348 | 49.944559 | 46.264789 | 7/7 | 0 | 0 | 0 | 86 | 0 | 85 | 0 | 96 | 2219 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 128.175717 | 83.659285 | 44.516432 | 7/7 | 0 | 0 | 0 | 86 | 0 | 85 | 0 | 96 | 2219 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 87.231848 | 50.167844 | 37.064004 | 7/7 | 0 | 0 | 0 | 84 | 0 | 83 | 0 | 96 | 2221 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 138.425741 | 98.895894 | 39.529847 | 7/7 | 0 | 0 | 0 | 172 | 0 | 85 | 0 | 188 | 3370 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 91.989769 | 52.7967 | 39.193069 | 7/7 | 0 | 0 | 0 | 87 | 0 | 85 | 0 | 97 | 2219 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 87.401005 | 50.553512 | 36.847493 | 7/7 | 0 | 0 | 0 | 88 | 0 | 85 | 0 | 98 | 2219 | 31 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 29.553955 | 29.553955 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 522 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.688128 | 23.688128 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 522 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 130.018501 | 93.744342 | 36.274159 | 7/7 | 0 | 0 | 0 | 132 | 0 | 84 | 0 | 187 | 3121 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 186.101619 | 148.049909 | 38.05171 | 7/7 | 0 | 0 | 0 | 122 | 0 | 79 | 0 | 360 | 4005 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 110.170709 | 110.170709 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 685 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.744579 | 7.744579 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 685 | 0 | completed |
| legacy-goranov | 10.667889 | 10.667889 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 153 | 1071 | 0 | completed |
| legacy-bulaev | 4.485677 | 0.303045 | 4.182632 | 7/7 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 29 | 0 | 0 | 3 | 21 | 190 | complete-epsilon |
## d6-simplex-vertices-first-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 88.81831 | 49.04199 | 39.77632 | 7/7 | 0 | 0 | 0 | 86 | 0 | 85 | 0 | 96 | 2192 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 0.874842 | 0.874842 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 87.360914 | 49.177692 | 38.183222 | 7/7 | 0 | 0 | 0 | 86 | 0 | 86 | 0 | 96 | 2307 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 4.616492 | 4.616492 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 11 | 7 | 0 | 0 | 0 | 0 | complete |
| a43-order | 93.945905 | 55.937218 | 38.008687 | 7/7 | 0 | 0 | 0 | 87 | 0 | 85 | 0 | 97 | 2192 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 89.555283 | 48.644797 | 40.910486 | 7/7 | 0 | 0 | 0 | 87 | 0 | 85 | 0 | 97 | 2192 | 24 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 23.610812 | 23.610812 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.30371 | 29.30371 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 24.347926 | 24.347926 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 485 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 227.975856 | 189.016059 | 38.959797 | 7/7 | 0 | 0 | 0 | 122 | 0 | 79 | 0 | 360 | 4005 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 93.03272 | 93.03272 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 665 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.043993 | 6.043993 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 683 | 0 | completed |
| legacy-goranov | 5.989796 | 5.989796 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 769 | 0 | completed |
| legacy-bulaev | 0.238161 | 0.238161 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
## d6-simplex-vertices-last-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 101.168695 | 55.272462 | 45.896233 | 7/7 | 0 | 0 | 0 | 89 | 0 | 88 | 0 | 96 | 2268 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 40.519511 | 2.245004 | 38.274507 | 7/7 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 1070 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 90.998151 | 49.860888 | 41.137263 | 7/7 | 0 | 0 | 0 | 86 | 0 | 86 | 0 | 96 | 2302 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 94.107031 | 52.337068 | 41.769963 | 7/7 | 0 | 0 | 0 | 89 | 0 | 88 | 0 | 96 | 2268 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 97.142508 | 57.44881 | 39.693698 | 7/7 | 0 | 0 | 0 | 90 | 0 | 88 | 0 | 97 | 2268 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 99.112613 | 61.347535 | 37.765078 | 7/7 | 0 | 0 | 0 | 91 | 0 | 88 | 0 | 98 | 2268 | 27 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 27.911478 | 27.911478 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 527 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.236242 | 29.236242 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 527 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 125.3666 | 87.661586 | 37.705014 | 7/7 | 0 | 0 | 0 | 114 | 0 | 86 | 0 | 189 | 3046 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 182.171396 | 146.513314 | 35.658082 | 7/7 | 0 | 0 | 0 | 122 | 0 | 79 | 0 | 360 | 4005 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 105.967333 | 105.967333 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 683 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.601262 | 7.601262 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 695 | 0 | completed |
| legacy-goranov | 15.156219 | 15.156219 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 175 | 1299 | 0 | completed |
| legacy-bulaev | 6.368829 | 0.439656 | 5.929173 | 7/7 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 28 | 0 | 0 | 4 | 28 | 274 | complete-epsilon |
## d6-cube-shuffled-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 165.995482 | 66.567881 | 99.427601 | 64/64 | 0 | 0 | 0 | 19 | 0 | 18 | 0 | 96 | 2896 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 94.249858 | 1.098896 | 93.150962 | 64/64 | 0 | 0 | 0 | 0 | 0 | 32 | 0 | 0 | 2019 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 119.761912 | 44.257388 | 75.504524 | 64/64 | 0 | 0 | 0 | 20 | 0 | 20 | 0 | 96 | 2994 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 131.905913 | 49.716385 | 82.189528 | 64/64 | 0 | 0 | 0 | 19 | 0 | 18 | 0 | 96 | 2896 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 133.696383 | 53.943715 | 79.752668 | 64/64 | 0 | 0 | 0 | 21 | 0 | 19 | 0 | 102 | 2859 | 204 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 139.015068 | 66.659025 | 72.356043 | 64/64 | 0 | 0 | 0 | 11 | 0 | 10 | 0 | 104 | 2733 | 340 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 192.054258 | 84.104947 | 107.949311 | 64/64 | 0 | 0 | 0 | 5 | 0 | 1 | 0 | 157 | 3073 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 128.968565 | 65.74584 | 63.222725 | 64/64 | 0 | 0 | 0 | 5 | 0 | 1 | 0 | 157 | 3073 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 146.14853 | 75.608869 | 70.539661 | 64/64 | 0 | 0 | 0 | 16 | 0 | 11 | 0 | 179 | 3522 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 193.965556 | 130.905075 | 63.060481 | 64/64 | 0 | 0 | 0 | 9 | 0 | 7 | 0 | 357 | 4311 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 192.796051 | 192.796051 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1047 | 0 | 0 | 0 | completed |
| legacy-shorikov | 16.586516 | 16.586516 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 905 | 0 | completed |
| legacy-goranov | 38.814805 | 38.814805 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1545 | 0 | completed |
| legacy-bulaev | 182.901385 | 31.72751 | 151.173875 | 64/64 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1682 | 0 | 0 | 51 | 524 | 2153 | complete-epsilon |
## d6-cube-vertices-first-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 116.340419 | 43.987938 | 72.352481 | 64/64 | 0 | 0 | 0 | 13 | 0 | 13 | 0 | 96 | 2829 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 84.000602 | 1.699816 | 82.300786 | 64/64 | 0 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 2034 | 38 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 129.117606 | 50.250466 | 78.86714 | 64/64 | 0 | 0 | 0 | 14 | 0 | 14 | 0 | 96 | 2826 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 120.955722 | 52.978219 | 67.977503 | 64/64 | 0 | 0 | 0 | 13 | 0 | 13 | 0 | 94 | 2855 | 38 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 188.806461 | 114.429957 | 74.376504 | 64/64 | 0 | 0 | 0 | 15 | 0 | 14 | 0 | 158 | 2933 | 1086 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 165.123712 | 93.017215 | 72.106497 | 64/64 | 0 | 0 | 0 | 19 | 0 | 18 | 0 | 138 | 2915 | 877 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 133.562148 | 67.786346 | 65.775802 | 64/64 | 0 | 0 | 0 | 5 | 0 | 1 | 0 | 157 | 3000 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 134.968977 | 69.353113 | 65.615864 | 64/64 | 0 | 0 | 0 | 5 | 0 | 1 | 0 | 157 | 3000 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 138.286056 | 67.05021 | 71.235846 | 64/64 | 0 | 0 | 0 | 8 | 0 | 2 | 0 | 165 | 3042 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 193.572346 | 127.698835 | 65.873511 | 64/64 | 0 | 0 | 0 | 9 | 0 | 7 | 0 | 357 | 4311 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 135.09525 | 135.09525 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 737 | 0 | 0 | 0 | completed |
| legacy-shorikov | 15.314482 | 15.314482 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 927 | 0 | completed |
| legacy-goranov | 16.422596 | 16.422596 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1423 | 0 | completed |
| legacy-bulaev | 12.139391 | 12.139391 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 76 | 703 | 2038 | completed |
## d6-cube-vertices-last-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 121.126904 | 47.919696 | 73.207208 | 64/64 | 0 | 0 | 0 | 23 | 0 | 22 | 0 | 96 | 2963 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 83.538108 | 2.186895 | 81.351213 | 64/64 | 0 | 0 | 0 | 0 | 0 | 32 | 0 | 0 | 2072 | 17 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 181.294037 | 63.141218 | 118.152819 | 64/64 | 0 | 0 | 0 | 20 | 0 | 20 | 0 | 96 | 2867 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 137.592802 | 59.128721 | 78.464081 | 64/64 | 0 | 0 | 0 | 23 | 0 | 22 | 0 | 96 | 2963 | 17 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 112.995821 | 46.355863 | 66.639958 | 64/64 | 0 | 0 | 0 | 16 | 0 | 14 | 0 | 97 | 2806 | 27 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 116.264848 | 45.886524 | 70.378324 | 64/64 | 0 | 0 | 0 | 16 | 0 | 14 | 0 | 97 | 2806 | 16 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 134.446348 | 67.120122 | 67.326226 | 64/64 | 0 | 0 | 0 | 6 | 0 | 2 | 0 | 158 | 3073 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 135.856669 | 69.098119 | 66.75855 | 64/64 | 0 | 0 | 0 | 6 | 0 | 2 | 0 | 158 | 3073 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 195.167747 | 90.672476 | 104.495271 | 64/64 | 0 | 0 | 0 | 21 | 0 | 19 | 0 | 188 | 3713 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 225.551915 | 154.004923 | 71.546992 | 64/64 | 0 | 0 | 0 | 9 | 0 | 7 | 0 | 357 | 4311 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 218.885139 | 218.885139 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1162 | 0 | 0 | 0 | completed |
| legacy-shorikov | 15.252532 | 15.252532 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 912 | 0 | completed |
| legacy-goranov | 25.545648 | 25.545648 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1734 | 0 | completed |
| legacy-bulaev | 74.825588 | 7.513121 | 67.312467 | 64/64 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1720 | 0 | 0 | 35 | 353 | 1844 | complete-epsilon |
## d6-crosspolytope-shuffled-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 128.015569 | 64.957532 | 63.058037 | 12/12 | 0 | 0 | 0 | 76 | 0 | 76 | 0 | 96 | 1326 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 81.768869 | 1.555383 | 80.213486 | 12/12 | 0 | 0 | 0 | 0 | 0 | 82 | 0 | 0 | 688 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 91.261175 | 51.110642 | 40.150533 | 12/12 | 0 | 0 | 0 | 79 | 0 | 79 | 0 | 96 | 1402 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 79.832287 | 45.864593 | 33.967694 | 12/12 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 94 | 1297 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 74.57262 | 40.353634 | 34.218986 | 12/12 | 0 | 0 | 0 | 77 | 0 | 76 | 0 | 97 | 1326 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 82.412045 | 46.554284 | 35.857761 | 12/12 | 0 | 0 | 0 | 77 | 0 | 76 | 0 | 97 | 1326 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 26.747979 | 26.747979 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 334 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 27.656205 | 27.656205 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 334 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 25.166196 | 25.166196 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 338 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 185.031846 | 143.36099 | 41.670856 | 12/12 | 0 | 0 | 0 | 158 | 0 | 71 | 0 | 362 | 2786 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 109.756335 | 109.756335 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 676 | 0 | 0 | 0 | completed |
| legacy-shorikov | 12.371197 | 12.371197 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 686 | 0 | completed |
| legacy-goranov | 17.342346 | 17.342346 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1480 | 0 | completed |
| legacy-bulaev | 9.125007 | 0.597639 | 8.527368 | 12/12 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 36 | 0 | 0 | 9 | 63 | 406 | complete-epsilon |
## d6-crosspolytope-vertices-first-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 78.256999 | 40.016786 | 38.240213 | 12/12 | 0 | 0 | 0 | 76 | 0 | 76 | 0 | 96 | 1336 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 30.126101 | 0.60609 | 29.520011 | 12/12 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 483 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 75.634989 | 43.542694 | 32.092295 | 12/12 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 1268 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 54.500216 | 26.415181 | 28.085035 | 12/12 | 0 | 0 | 0 | 49 | 0 | 49 | 0 | 64 | 924 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 80.943265 | 45.43716 | 35.506105 | 12/12 | 0 | 0 | 0 | 80 | 0 | 79 | 0 | 97 | 1387 | 51 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 80.993342 | 42.486821 | 38.506521 | 12/12 | 0 | 0 | 0 | 80 | 0 | 79 | 0 | 97 | 1387 | 55 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.404497 | 24.404497 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 27.561919 | 27.561919 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 23.225145 | 23.225145 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 402 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 172.674337 | 139.934607 | 32.73973 | 12/12 | 0 | 0 | 0 | 158 | 0 | 71 | 0 | 362 | 2786 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 129.567808 | 129.567808 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 658 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.274889 | 8.274889 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 678 | 0 | completed |
| legacy-goranov | 17.652096 | 17.652096 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 11.505086 | 0.740885 | 10.764201 | 12/12 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 30 | 0 | 0 | 11 | 77 | 410 | complete-epsilon |
## d6-crosspolytope-vertices-last-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 76.589799 | 43.662612 | 32.927187 | 12/12 | 0 | 0 | 0 | 80 | 0 | 80 | 0 | 96 | 1333 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 82.254061 | 45.416626 | 36.837435 | 12/12 | 0 | 0 | 0 | 80 | 0 | 80 | 0 | 96 | 1333 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 78.425599 | 42.274781 | 36.150818 | 12/12 | 0 | 0 | 0 | 78 | 0 | 78 | 0 | 96 | 1365 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 116.645766 | 85.458835 | 31.186931 | 12/12 | 0 | 0 | 0 | 156 | 0 | 76 | 0 | 188 | 1990 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 78.016185 | 42.469501 | 35.546684 | 12/12 | 0 | 0 | 0 | 81 | 0 | 80 | 0 | 97 | 1333 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 80.228292 | 44.15025 | 36.078042 | 12/12 | 0 | 0 | 0 | 82 | 0 | 80 | 0 | 98 | 1333 | 21 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 28.624077 | 28.624077 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 34.204668 | 34.204668 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 31.797561 | 31.797561 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 403 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 193.274049 | 159.415239 | 33.85881 | 12/12 | 0 | 0 | 0 | 158 | 0 | 71 | 0 | 362 | 2786 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 117.960544 | 117.960544 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 680 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.651828 | 7.651828 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 666 | 0 | completed |
| legacy-goranov | 16.993416 | 16.993416 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 6.427147 | 0.692624 | 5.734523 | 12/12 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 30 | 0 | 0 | 11 | 77 | 410 | complete-epsilon |
## d6-sphere-shuffled-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 110.997567 | 45.069441 | 65.928126 | 32/32 | 0 | 0 | 0 | 55 | 0 | 55 | 0 | 96 | 1874 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 57.179848 | 2.96787 | 54.211978 | 32/32 | 0 | 0 | 0 | 0 | 0 | 61 | 0 | 0 | 1118 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 114.118111 | 51.69459 | 62.423521 | 32/32 | 0 | 0 | 0 | 56 | 0 | 55 | 0 | 96 | 1900 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 93.721851 | 49.141584 | 44.580267 | 32/32 | 0 | 0 | 0 | 53 | 0 | 53 | 0 | 93 | 1825 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 171.790067 | 125.027444 | 46.762623 | 32/32 | 0 | 0 | 0 | 99 | 0 | 48 | 0 | 171 | 1691 | 1702 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 170.742017 | 118.927298 | 51.814719 | 32/32 | 0 | 0 | 0 | 99 | 0 | 48 | 0 | 171 | 1691 | 1705 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 246.548467 | 142.997321 | 103.551146 | 32/32 | 0 | 0 | 0 | 104 | 0 | 52 | 0 | 173 | 2394 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 210.688332 | 134.15308 | 76.535252 | 32/32 | 0 | 0 | 0 | 104 | 0 | 52 | 0 | 173 | 2394 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 145.447941 | 92.119325 | 53.328616 | 32/32 | 0 | 0 | 0 | 106 | 0 | 51 | 0 | 181 | 2422 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 185.709873 | 140.133797 | 45.576076 | 32/32 | 0 | 0 | 0 | 94 | 0 | 41 | 0 | 327 | 3064 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 122.998671 | 122.998671 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 745 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.821334 | 8.821334 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 13.192819 | 13.192819 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1102 | 0 | completed |
| legacy-bulaev | 1.383712 | 1.383712 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 452 | completed |
## d6-sphere-vertices-first-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 98.442617 | 47.120284 | 51.322333 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 96 | 1933 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 63.857938 | 1.275456 | 62.582482 | 32/32 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 | 1172 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 128.237595 | 48.651851 | 79.585744 | 32/32 | 0 | 0 | 0 | 57 | 0 | 57 | 0 | 96 | 1922 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 129.696944 | 63.929455 | 65.767489 | 32/32 | 0 | 0 | 0 | 53 | 0 | 53 | 0 | 95 | 1858 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 110.123773 | 58.291873 | 51.8319 | 32/32 | 0 | 0 | 0 | 59 | 0 | 58 | 0 | 110 | 1931 | 226 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 109.624543 | 50.923884 | 58.700659 | 32/32 | 0 | 0 | 0 | 59 | 0 | 58 | 0 | 102 | 1931 | 99 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 117.5725 | 70.258125 | 47.314375 | 32/32 | 0 | 0 | 0 | 100 | 0 | 50 | 0 | 171 | 2341 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 120.132283 | 70.378813 | 49.75347 | 32/32 | 0 | 0 | 0 | 100 | 0 | 50 | 0 | 171 | 2341 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 145.064298 | 84.500043 | 60.564255 | 32/32 | 0 | 0 | 0 | 102 | 0 | 51 | 0 | 177 | 2386 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 191.865473 | 144.405617 | 47.459856 | 32/32 | 0 | 0 | 0 | 94 | 0 | 41 | 0 | 327 | 3064 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 133.212097 | 133.212097 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 745 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.320566 | 8.320566 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 11.340887 | 11.340887 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.424988 | 1.424988 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
## d6-sphere-vertices-last-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 101.214089 | 50.495402 | 50.718687 | 32/32 | 0 | 0 | 0 | 55 | 0 | 54 | 0 | 96 | 1846 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 111.345451 | 55.585283 | 55.760168 | 32/32 | 0 | 0 | 0 | 55 | 0 | 54 | 0 | 96 | 1846 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 109.898323 | 55.116992 | 54.781331 | 32/32 | 0 | 0 | 0 | 57 | 0 | 57 | 0 | 96 | 1922 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 163.736158 | 112.868078 | 50.86808 | 32/32 | 0 | 0 | 0 | 106 | 0 | 51 | 0 | 182 | 2534 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 100.05967 | 51.185861 | 48.873809 | 32/32 | 0 | 0 | 0 | 57 | 0 | 54 | 0 | 98 | 1846 | 17 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 100.943032 | 50.179227 | 50.763805 | 32/32 | 0 | 0 | 0 | 57 | 0 | 54 | 0 | 98 | 1846 | 20 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 142.782207 | 84.724515 | 58.057692 | 32/32 | 0 | 0 | 0 | 100 | 0 | 50 | 0 | 171 | 2342 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 198.457376 | 126.51033 | 71.947046 | 32/32 | 0 | 0 | 0 | 100 | 0 | 50 | 0 | 171 | 2342 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 163.385621 | 99.10011 | 64.285511 | 32/32 | 0 | 0 | 0 | 102 | 0 | 51 | 0 | 177 | 2386 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 265.17423 | 175.14926 | 90.02497 | 32/32 | 0 | 0 | 0 | 94 | 0 | 41 | 0 | 327 | 3064 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 138.38495 | 138.38495 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 747 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.286621 | 9.286621 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 721 | 0 | completed |
| legacy-goranov | 13.472187 | 13.472187 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.768192 | 1.768192 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
## d6-affine-slice-shuffled-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 91.47035 | 51.157155 | 40.313195 | 16/16 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 96 | 1328 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 50.315978 | 0.786003 | 49.529975 | 16/16 | 0 | 0 | 0 | 0 | 0 | 80 | 0 | 0 | 849 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 85.246375 | 48.284551 | 36.961824 | 16/16 | 0 | 0 | 0 | 70 | 0 | 70 | 0 | 96 | 1429 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 83.958348 | 48.126918 | 35.83143 | 16/16 | 0 | 0 | 0 | 67 | 0 | 67 | 0 | 96 | 1328 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 86.545646 | 43.014058 | 43.531588 | 16/16 | 0 | 0 | 0 | 68 | 0 | 67 | 0 | 97 | 1328 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 147.763484 | 75.556485 | 72.206999 | 16/16 | 0 | 0 | 0 | 68 | 0 | 67 | 0 | 97 | 1328 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 88.01254 | 66.97436 | 21.03818 | 16/16 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 107 | 755 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 79.364065 | 56.74082 | 22.623245 | 16/16 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 107 | 755 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 206.548372 | 158.178753 | 48.369619 | 16/16 | 0 | 0 | 0 | 116 | 0 | 72 | 0 | 187 | 2016 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 285.605062 | 251.673686 | 33.931376 | 16/16 | 0 | 0 | 0 | 126 | 0 | 60 | 0 | 337 | 2580 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 106.366479 | 106.366479 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 657 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.692126 | 8.692126 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 593 | 0 | completed |
| legacy-goranov | 9.181649 | 9.181649 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 823 | 0 | completed |
| legacy-bulaev | 20.976857 | 1.858218 | 19.118639 | 16/16 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 208 | 0 | 0 | 19 | 117 | 946 | complete-epsilon |
## d6-affine-slice-vertices-first-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 90.728909 | 48.566644 | 42.162265 | 16/16 | 0 | 0 | 0 | 70 | 0 | 70 | 0 | 96 | 1502 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 48.687471 | 0.701634 | 47.985837 | 16/16 | 0 | 0 | 0 | 0 | 0 | 80 | 0 | 0 | 869 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 101.981723 | 51.596462 | 50.385261 | 16/16 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 1498 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 83.981604 | 43.798385 | 40.183219 | 16/16 | 0 | 0 | 0 | 70 | 0 | 70 | 0 | 96 | 1502 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 83.167175 | 43.489194 | 39.677981 | 16/16 | 0 | 0 | 0 | 72 | 0 | 71 | 0 | 96 | 1460 | 20 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 89.282688 | 47.72337 | 41.559318 | 16/16 | 0 | 0 | 0 | 71 | 0 | 70 | 0 | 97 | 1502 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 115.117342 | 73.462201 | 41.655141 | 16/16 | 0 | 0 | 0 | 117 | 0 | 58 | 0 | 165 | 1767 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 126.355631 | 80.821181 | 45.53445 | 16/16 | 0 | 0 | 0 | 117 | 0 | 58 | 0 | 165 | 1767 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 88.603334 | 57.609795 | 30.993539 | 16/16 | 0 | 0 | 0 | 99 | 0 | 49 | 0 | 160 | 1608 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 179.267149 | 132.680808 | 46.586341 | 16/16 | 0 | 0 | 0 | 126 | 0 | 60 | 0 | 337 | 2580 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 80.745122 | 80.745122 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 481 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.265042 | 7.265042 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 536 | 0 | completed |
| legacy-goranov | 5.115443 | 5.115443 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 677 | 0 | completed |
| legacy-bulaev | 15.840182 | 4.230683 | 11.609499 | 16/16 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 189 | 0 | 0 | 36 | 199 | 1069 | complete-epsilon |
## d6-affine-slice-vertices-last-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 87.301059 | 45.40615 | 41.894909 | 16/16 | 0 | 0 | 0 | 76 | 0 | 76 | 0 | 96 | 1504 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 93.536629 | 50.976474 | 42.560155 | 16/16 | 0 | 0 | 0 | 76 | 0 | 76 | 0 | 96 | 1504 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 81.148461 | 45.306066 | 35.842395 | 16/16 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 1442 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 157.695934 | 102.459024 | 55.23691 | 16/16 | 0 | 0 | 0 | 149 | 0 | 73 | 0 | 188 | 2194 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 93.075601 | 55.13543 | 37.940171 | 16/16 | 0 | 0 | 0 | 77 | 0 | 76 | 0 | 97 | 1504 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 225.157933 | 177.461382 | 47.696551 | 16/16 | 0 | 0 | 0 | 77 | 0 | 76 | 0 | 97 | 1504 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 92.374875 | 66.86401 | 25.510865 | 16/16 | 0 | 0 | 0 | 91 | 0 | 45 | 0 | 152 | 1555 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 85.02253 | 59.047005 | 25.975525 | 16/16 | 0 | 0 | 0 | 91 | 0 | 45 | 0 | 152 | 1555 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 111.644025 | 76.013322 | 35.630703 | 16/16 | 0 | 0 | 0 | 89 | 0 | 72 | 0 | 188 | 2060 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 172.600722 | 131.898576 | 40.702146 | 16/16 | 0 | 0 | 0 | 126 | 0 | 60 | 0 | 337 | 2580 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 141.77683 | 141.77683 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 857 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.356396 | 7.356396 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 537 | 0 | completed |
| legacy-goranov | 12.019472 | 12.019472 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 166 | 1097 | 0 | completed |
| legacy-bulaev | 11.135271 | 2.16685 | 8.968421 | 16/16 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 188 | 0 | 0 | 22 | 131 | 1092 | complete-epsilon |
## d6-ill-conditioned-simplex-shuffled-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 112.183136 | 53.696544 | 58.486592 | 7/7 | 0 | 0 | 0 | 86 | 3 | 86 | 0 | 96 | 2191 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 148.887801 | 73.684787 | 75.203014 | 7/7 | 0 | 0 | 0 | 86 | 3 | 86 | 0 | 96 | 2191 | 6 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 100.943659 | 51.591223 | 49.352436 | 7/7 | 0 | 0 | 0 | 85 | 1 | 85 | 0 | 96 | 2043 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 149.299799 | 103.740137 | 45.559662 | 7/7 | 0 | 0 | 0 | 171 | 3 | 85 | 0 | 189 | 3202 | 6 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-order | 102.192506 | 64.443493 | 37.749013 | 7/7 | 0 | 0 | 0 | 87 | 2 | 82 | 0 | 100 | 2046 | 172 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 103.118542 | 62.825671 | 40.292871 | 7/7 | 0 | 0 | 0 | 89 | 2 | 83 | 0 | 101 | 2043 | 194 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 120.4648 | 78.737652 | 41.727148 | 7/7 | 0 | 0 | 0 | 149 | 0 | 74 | 0 | 171 | 2543 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 124.685915 | 89.765855 | 34.92006 | 7/7 | 0 | 0 | 0 | 149 | 0 | 74 | 0 | 171 | 2543 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 136.272506 | 92.276538 | 43.995968 | 7/7 | 0 | 0 | 0 | 100 | 0 | 84 | 0 | 188 | 3028 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 195.524288 | 155.331081 | 40.193207 | 7/7 | 0 | 0 | 0 | 147 | 1 | 79 | 0 | 361 | 3616 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| btulshor | 80.982446 | 80.982446 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 496 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.152878 | 6.152878 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 499 | 0 | completed |
| legacy-goranov | 8.767695 | 8.767695 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 911 | 0 | completed |
| legacy-bulaev | 0.395446 | 0.395446 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 14 | 157 | completed |
## d6-ill-conditioned-simplex-vertices-first-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 91.237218 | 54.252626 | 36.984592 | 7/7 | 0 | 0 | 0 | 84 | 0 | 84 | 0 | 96 | 2161 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 4.272798 | 4.272798 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 90.179739 | 49.937294 | 40.242445 | 7/7 | 0 | 0 | 0 | 82 | 1 | 82 | 0 | 96 | 1962 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 10.522547 | 10.522547 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 6 | 7 | 0 | 0 | 0 | 0 | complete |
| a43-order | 93.587194 | 52.15457 | 41.432624 | 7/7 | 0 | 0 | 0 | 85 | 0 | 84 | 0 | 97 | 2161 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 86.99047 | 45.492823 | 41.497647 | 7/7 | 0 | 0 | 0 | 85 | 0 | 84 | 0 | 97 | 2161 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 139.551102 | 106.338262 | 33.21284 | 7/7 | 0 | 0 | 0 | 146 | 1 | 72 | 0 | 170 | 2451 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 112.365493 | 80.155934 | 32.209559 | 7/7 | 0 | 0 | 0 | 146 | 1 | 72 | 0 | 170 | 2451 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 126.883845 | 86.16368 | 40.720165 | 7/7 | 0 | 0 | 0 | 95 | 0 | 78 | 0 | 183 | 2995 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 222.001488 | 173.566009 | 48.435479 | 7/7 | 0 | 0 | 0 | 147 | 1 | 79 | 0 | 361 | 3616 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| btulshor | 81.123946 | 81.123946 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 490 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.908082 | 4.908082 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 498 | 0 | completed |
| legacy-goranov | 10.492305 | 10.492305 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 899 | 0 | completed |
| legacy-bulaev | 0.249266 | 0.249266 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
## d6-ill-conditioned-simplex-vertices-last-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 105.71974 | 59.258067 | 46.461673 | 7/7 | 0 | 0 | 0 | 87 | 0 | 86 | 0 | 96 | 2047 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 43.631601 | 1.23369 | 42.397911 | 7/7 | 0 | 0 | 0 | 0 | 0 | 89 | 0 | 0 | 979 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 92.66863 | 52.877365 | 39.791265 | 7/7 | 0 | 0 | 0 | 82 | 1 | 82 | 0 | 96 | 1962 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 104.990239 | 57.932325 | 47.057914 | 7/7 | 0 | 0 | 0 | 87 | 0 | 86 | 0 | 96 | 2047 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 104.44638 | 66.221951 | 38.224429 | 7/7 | 0 | 0 | 0 | 94 | 0 | 86 | 0 | 103 | 2047 | 183 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 98.968875 | 59.022141 | 39.946734 | 7/7 | 0 | 0 | 0 | 94 | 0 | 86 | 0 | 103 | 2047 | 202 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 143.584552 | 86.801408 | 56.783144 | 7/7 | 0 | 0 | 0 | 146 | 1 | 72 | 0 | 170 | 2451 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 176.965432 | 125.956063 | 51.009369 | 7/7 | 0 | 0 | 0 | 146 | 1 | 72 | 0 | 170 | 2451 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 148.693221 | 104.01755 | 44.675671 | 7/7 | 0 | 0 | 0 | 103 | 0 | 88 | 0 | 189 | 3035 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 200.590561 | 161.846159 | 38.744402 | 7/7 | 0 | 0 | 0 | 147 | 1 | 79 | 0 | 361 | 3616 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| btulshor | 82.242606 | 82.242606 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.60811 | 4.60811 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 509 | 0 | completed |
| legacy-goranov | 12.542869 | 12.542869 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 912 | 0 | completed |
| legacy-bulaev | 4.801223 | 0.556152 | 4.245071 | 7/7 | 0 | 0 | 0 | 0 | 1 | 5 | 0 | 0 | 52 | 0 | 0 | 8 | 50 | 418 | incomplete-epsilon |
## d8-simplex-shuffled-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 158.832403 | 105.812909 | 53.019494 | 9/9 | 0 | 0 | 0 | 76 | 0 | 75 | 0 | 96 | 2384 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 58.267777 | 2.648202 | 55.619575 | 9/9 | 0 | 0 | 0 | 0 | 0 | 87 | 0 | 0 | 1276 | 22 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 101.185103 | 61.185499 | 39.999604 | 9/9 | 0 | 0 | 0 | 80 | 0 | 79 | 0 | 96 | 2453 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 96.899804 | 58.621597 | 38.278207 | 9/9 | 0 | 0 | 0 | 76 | 0 | 75 | 0 | 96 | 2384 | 22 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 98.490387 | 61.9106 | 36.579787 | 9/9 | 0 | 0 | 0 | 75 | 0 | 71 | 0 | 98 | 2356 | 112 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 97.826048 | 60.917585 | 36.908463 | 9/9 | 0 | 0 | 0 | 77 | 0 | 73 | 0 | 98 | 2392 | 109 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 26.491798 | 26.491798 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 561 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.419303 | 25.419303 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 561 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 148.560589 | 107.506719 | 41.05387 | 9/9 | 0 | 0 | 0 | 115 | 0 | 79 | 0 | 188 | 3519 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 180.634935 | 142.564508 | 38.070427 | 9/9 | 0 | 0 | 0 | 96 | 0 | 67 | 0 | 345 | 4135 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 145.287511 | 145.287511 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 893 | 0 | 0 | 0 | completed |
| legacy-shorikov | 15.587145 | 15.587145 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 913 | 0 | completed |
| legacy-goranov | 22.597683 | 22.597683 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1429 | 0 | completed |
| legacy-bulaev | 10.684092 | 1.165106 | 9.518986 | 9/9 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 36 | 0 | 0 | 4 | 37 | 247 | complete-epsilon |
## d8-simplex-vertices-first-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 99.330587 | 62.025979 | 37.304608 | 9/9 | 0 | 0 | 0 | 75 | 0 | 74 | 0 | 96 | 2489 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 1.053149 | 1.053149 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 98.008058 | 51.674615 | 46.333443 | 9/9 | 0 | 0 | 0 | 80 | 0 | 79 | 0 | 96 | 2489 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 2.845995 | 2.845995 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 11 | 9 | 0 | 0 | 0 | 0 | complete |
| a43-order | 99.796852 | 59.41605 | 40.380802 | 9/9 | 0 | 0 | 0 | 76 | 0 | 74 | 0 | 97 | 2489 | 13 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 97.63489 | 57.680125 | 39.954765 | 9/9 | 0 | 0 | 0 | 76 | 0 | 74 | 0 | 97 | 2489 | 17 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 24.052563 | 24.052563 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 535 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.883193 | 26.883193 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 535 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 29.185257 | 29.185257 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 537 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 183.913251 | 143.86832 | 40.044931 | 9/9 | 0 | 0 | 0 | 96 | 0 | 67 | 0 | 345 | 4135 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 136.795832 | 136.795832 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 855 | 0 | 0 | 0 | completed |
| legacy-shorikov | 25.670804 | 25.670804 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 881 | 0 | completed |
| legacy-goranov | 8.016752 | 8.016752 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 920 | 0 | completed |
| legacy-bulaev | 0.292848 | 0.292848 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
## d8-simplex-vertices-last-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 96.92355 | 53.905651 | 43.017899 | 9/9 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 96 | 2527 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 49.398463 | 2.275176 | 47.123287 | 9/9 | 0 | 0 | 0 | 0 | 0 | 87 | 0 | 0 | 1215 | 22 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 168.427097 | 109.270301 | 59.156796 | 9/9 | 0 | 0 | 0 | 77 | 0 | 76 | 0 | 96 | 2412 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 98.708014 | 59.270499 | 39.437515 | 9/9 | 0 | 0 | 0 | 83 | 0 | 82 | 0 | 96 | 2527 | 22 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 104.263882 | 63.08667 | 41.177212 | 9/9 | 0 | 0 | 0 | 84 | 0 | 82 | 0 | 97 | 2527 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 100.497089 | 59.374634 | 41.122455 | 9/9 | 0 | 0 | 0 | 84 | 0 | 82 | 0 | 97 | 2527 | 19 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 26.542992 | 26.542992 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 554 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.056472 | 26.056472 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 554 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 138.756647 | 98.071543 | 40.685104 | 9/9 | 0 | 0 | 0 | 101 | 0 | 80 | 0 | 187 | 3478 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 251.376435 | 215.395963 | 35.980472 | 9/9 | 0 | 0 | 0 | 96 | 0 | 67 | 0 | 345 | 4135 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 143.640006 | 143.640006 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 888 | 0 | 0 | 0 | completed |
| legacy-shorikov | 12.238078 | 12.238078 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 880 | 0 | completed |
| legacy-goranov | 27.166681 | 27.166681 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 165 | 1823 | 0 | completed |
| legacy-bulaev | 10.898855 | 1.385666 | 9.513189 | 9/9 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 37 | 0 | 0 | 6 | 56 | 405 | complete-epsilon |
## d8-cube-shuffled-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 932.185516 | 250.174868 | 682.010648 | 256/256 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 264 | 16590 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 1090.464138 | 288.674334 | 801.789804 | 256/256 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 264 | 16590 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 1001.17286 | 297.646665 | 703.526195 | 256/256 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 264 | 16525 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 1109.916429 | 519.877658 | 590.038771 | 256/256 | 0 | 0 | 0 | 4 | 0 | 2 | 0 | 522 | 21484 | 11 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 959.55133 | 321.494107 | 638.057223 | 256/256 | 0 | 0 | 0 | 3 | 0 | 2 | 0 | 277 | 16590 | 417 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 1030.219634 | 349.485482 | 680.734152 | 256/256 | 0 | 0 | 0 | 3 | 0 | 2 | 0 | 267 | 16590 | 123 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 1187.394683 | 616.994877 | 570.399806 | 256/256 | 0 | 0 | 0 | 3 | 0 | 1 | 0 | 513 | 20254 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 1024.88244 | 449.073785 | 575.808655 | 256/256 | 0 | 0 | 0 | 3 | 0 | 1 | 0 | 513 | 20254 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 988.779883 | 423.564665 | 565.215218 | 256/256 | 0 | 0 | 0 | 7 | 0 | 4 | 0 | 523 | 19973 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 1367.584994 | 799.999198 | 567.585796 | 256/256 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1442 | 27078 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 2198.946073 | 2198.946073 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4152 | 0 | 0 | 0 | completed |
| legacy-shorikov | 223.222184 | 223.222184 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3714 | 0 | completed |
| legacy-goranov | 333.808448 | 333.808448 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 514 | 7483 | 0 | completed |
| legacy-bulaev | 203.668498 | 203.668498 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 233 | 3589 | 1825 | completed |
## d8-cube-vertices-first-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 863.701581 | 334.665755 | 529.035826 | 256/256 | 0 | 0 | 0 | 5 | 0 | 5 | 0 | 264 | 16354 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 590.283901 | 13.936636 | 576.347265 | 256/256 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 11622 | 178 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 817.028357 | 280.999664 | 536.028693 | 256/256 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 264 | 16235 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 864.145355 | 310.063814 | 554.081541 | 256/256 | 0 | 0 | 0 | 5 | 0 | 5 | 0 | 264 | 16354 | 178 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 1529.645604 | 923.291393 | 606.354211 | 256/256 | 0 | 0 | 0 | 4 | 0 | 2 | 0 | 520 | 16014 | 8167 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 822.001807 | 286.259958 | 535.741849 | 256/256 | 0 | 0 | 0 | 6 | 0 | 5 | 0 | 270 | 16347 | 333 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 946.928532 | 396.540312 | 550.38822 | 256/256 | 0 | 0 | 0 | 8 | 0 | 3 | 0 | 516 | 19173 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 1049.524092 | 413.25338 | 636.270712 | 256/256 | 0 | 0 | 0 | 8 | 0 | 3 | 0 | 516 | 19173 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 1382.695384 | 561.358882 | 821.336502 | 256/256 | 0 | 0 | 0 | 8 | 0 | 3 | 0 | 523 | 19189 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 1675.762989 | 1086.660393 | 589.102596 | 256/256 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1442 | 27078 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 1602.001375 | 1602.001375 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2889 | 0 | 0 | 0 | completed |
| legacy-shorikov | 166.342308 | 166.342308 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 325.070502 | 325.070502 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 512 | 7737 | 0 | completed |
| legacy-bulaev | 210.833873 | 210.833873 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 253 | 3432 | 1560 | completed |
## d8-cube-vertices-last-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 854.178741 | 261.441575 | 592.737166 | 256/256 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 264 | 17002 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 707.27523 | 9.851294 | 697.423936 | 256/256 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 12398 | 65 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 776.478596 | 244.76245 | 531.716146 | 256/256 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 264 | 16375 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 957.265357 | 383.151512 | 574.113845 | 256/256 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 264 | 17002 | 65 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 783.634403 | 242.696381 | 540.938022 | 256/256 | 0 | 0 | 0 | 4 | 0 | 3 | 0 | 265 | 16997 | 29 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 816.599372 | 263.467693 | 553.131679 | 256/256 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 264 | 16931 | 47 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 1059.982019 | 417.421898 | 642.560121 | 256/256 | 0 | 0 | 0 | 13 | 0 | 6 | 0 | 518 | 19275 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 1736.358343 | 971.68837 | 764.669973 | 256/256 | 0 | 0 | 0 | 13 | 0 | 6 | 0 | 518 | 19275 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 459.623417 | 459.623417 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 523 | 8055 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 1544.249852 | 987.180052 | 557.0698 | 256/256 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1442 | 27078 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 1690.179271 | 1690.179271 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3234 | 0 | 0 | 0 | completed |
| legacy-shorikov | 186.406745 | 186.406745 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 399.525568 | 399.525568 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 519 | 7956 | 0 | completed |
| legacy-bulaev | 181.344731 | 181.344731 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 224 | 3064 | 1560 | completed |
## d8-crosspolytope-shuffled-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 113.705406 | 59.885036 | 53.82037 | 16/16 | 0 | 0 | 0 | 72 | 0 | 72 | 0 | 96 | 1502 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 106.529414 | 63.854441 | 42.674973 | 16/16 | 0 | 0 | 0 | 72 | 0 | 72 | 0 | 96 | 1502 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 129.913098 | 66.778589 | 63.134509 | 16/16 | 0 | 0 | 0 | 74 | 0 | 74 | 0 | 96 | 1556 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 190.924407 | 119.586039 | 71.338368 | 16/16 | 0 | 0 | 0 | 140 | 0 | 68 | 0 | 184 | 2210 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 98.086695 | 57.318341 | 40.768354 | 16/16 | 0 | 0 | 0 | 73 | 0 | 72 | 0 | 97 | 1502 | 5 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 102.713173 | 57.422615 | 45.290558 | 16/16 | 0 | 0 | 0 | 73 | 0 | 72 | 0 | 97 | 1502 | 10 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 26.179602 | 26.179602 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 320 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 31.45659 | 31.45659 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 320 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 30.796652 | 30.796652 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 111 | 324 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 188.226548 | 149.500586 | 38.725962 | 16/16 | 0 | 0 | 0 | 141 | 0 | 68 | 0 | 366 | 3083 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 144.022244 | 144.022244 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 870 | 0 | 0 | 0 | completed |
| legacy-shorikov | 17.10593 | 17.10593 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 876 | 0 | completed |
| legacy-goranov | 34.996256 | 34.996256 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1761 | 0 | completed |
| legacy-bulaev | 14.242126 | 1.584996 | 12.65713 | 16/16 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 46 | 0 | 0 | 13 | 117 | 538 | complete-epsilon |
## d8-crosspolytope-vertices-first-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 84.401979 | 46.308018 | 38.093961 | 16/16 | 0 | 0 | 0 | 73 | 0 | 73 | 0 | 96 | 1524 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 35.655494 | 0.779437 | 34.876057 | 16/16 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 542 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 85.627358 | 46.289858 | 39.3375 | 16/16 | 0 | 0 | 0 | 71 | 0 | 71 | 0 | 96 | 1465 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 63.675366 | 31.625049 | 32.050317 | 16/16 | 0 | 0 | 0 | 47 | 0 | 47 | 0 | 68 | 1074 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 95.569097 | 50.826939 | 44.742158 | 16/16 | 0 | 0 | 0 | 74 | 0 | 73 | 0 | 100 | 1520 | 76 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 92.716258 | 52.490088 | 40.22617 | 16/16 | 0 | 0 | 0 | 74 | 0 | 73 | 0 | 100 | 1520 | 79 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 29.079585 | 29.079585 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 506 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 32.569453 | 32.569453 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 506 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 32.18602 | 32.18602 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 111 | 508 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 227.537996 | 163.736216 | 63.80178 | 16/16 | 0 | 0 | 0 | 141 | 0 | 68 | 0 | 366 | 3083 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 129.432793 | 129.432793 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 835 | 0 | 0 | 0 | completed |
| legacy-shorikov | 35.488363 | 35.488363 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 865 | 0 | completed |
| legacy-goranov | 38.644945 | 38.644945 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1746 | 0 | completed |
| legacy-bulaev | 19.388298 | 2.220768 | 17.16753 | 16/16 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 54 | 0 | 0 | 11 | 99 | 452 | complete-epsilon |
## d8-crosspolytope-vertices-last-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 91.884997 | 49.22539 | 42.659607 | 16/16 | 0 | 0 | 0 | 72 | 0 | 72 | 0 | 96 | 1500 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 89.105004 | 53.005104 | 36.0999 | 16/16 | 0 | 0 | 0 | 72 | 0 | 72 | 0 | 96 | 1500 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 92.851681 | 51.655335 | 41.196346 | 16/16 | 0 | 0 | 0 | 71 | 0 | 71 | 0 | 96 | 1438 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 128.494745 | 90.551643 | 37.943102 | 16/16 | 0 | 0 | 0 | 140 | 0 | 68 | 0 | 184 | 2202 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 89.709137 | 44.288114 | 45.421023 | 16/16 | 0 | 0 | 0 | 73 | 0 | 72 | 0 | 97 | 1500 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 94.376054 | 52.147303 | 42.228751 | 16/16 | 0 | 0 | 0 | 73 | 0 | 72 | 0 | 97 | 1500 | 7 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 25.83144 | 25.83144 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 373 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.760477 | 28.760477 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 373 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 30.319491 | 30.319491 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 112 | 375 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 178.51864 | 140.831439 | 37.687201 | 16/16 | 0 | 0 | 0 | 141 | 0 | 68 | 0 | 366 | 3083 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 152.604786 | 152.604786 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 896 | 0 | 0 | 0 | completed |
| legacy-shorikov | 10.357649 | 10.357649 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 848 | 0 | completed |
| legacy-goranov | 29.503944 | 29.503944 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1750 | 0 | completed |
| legacy-bulaev | 9.731724 | 1.487496 | 8.244228 | 16/16 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 54 | 0 | 0 | 11 | 99 | 452 | complete-epsilon |
## d8-sphere-shuffled-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 100.563364 | 45.142353 | 55.421011 | 32/32 | 0 | 0 | 0 | 59 | 0 | 59 | 0 | 96 | 2183 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 69.635199 | 1.436512 | 68.198687 | 32/32 | 0 | 0 | 0 | 0 | 1 | 63 | 0 | 0 | 1786 | 20 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 109.526755 | 51.880437 | 57.646318 | 32/32 | 0 | 0 | 0 | 58 | 0 | 58 | 0 | 96 | 2168 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 102.305992 | 46.570832 | 55.73516 | 32/32 | 0 | 0 | 0 | 56 | 1 | 56 | 0 | 95 | 2119 | 20 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-order | 142.326827 | 68.821748 | 73.505079 | 32/32 | 0 | 0 | 0 | 74 | 1 | 59 | 0 | 115 | 2587 | 374 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 192.113957 | 73.194561 | 118.919396 | 32/32 | 0 | 0 | 0 | 74 | 1 | 59 | 0 | 115 | 2587 | 377 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 237.856393 | 147.514975 | 90.341418 | 32/32 | 0 | 0 | 0 | 103 | 0 | 51 | 0 | 171 | 2739 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 193.730241 | 126.950536 | 66.779705 | 32/32 | 0 | 0 | 0 | 103 | 0 | 51 | 0 | 171 | 2739 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 142.317398 | 81.028187 | 61.289211 | 32/32 | 0 | 0 | 0 | 104 | 2 | 51 | 0 | 179 | 2676 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| recursive | 235.099237 | 170.245566 | 64.853671 | 32/32 | 0 | 0 | 0 | 106 | 0 | 47 | 0 | 346 | 3417 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 173.068583 | 173.068583 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1002 | 0 | 0 | 0 | completed |
| legacy-shorikov | 14.323282 | 14.323282 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 953 | 0 | completed |
| legacy-goranov | 21.879147 | 21.879147 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 2.529959 | 2.529959 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-sphere-vertices-first-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 114.494622 | 52.793342 | 61.70128 | 32/32 | 0 | 0 | 0 | 56 | 1 | 56 | 0 | 96 | 2153 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 94.795595 | 1.951667 | 92.843928 | 32/32 | 0 | 0 | 0 | 0 | 2 | 63 | 0 | 0 | 1757 | 14 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 106.405164 | 50.956496 | 55.448668 | 32/32 | 0 | 0 | 0 | 57 | 0 | 57 | 0 | 96 | 2181 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 108.781959 | 51.20241 | 57.579549 | 32/32 | 0 | 0 | 0 | 57 | 1 | 57 | 0 | 95 | 2168 | 14 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-order | 103.97892 | 48.956708 | 55.022212 | 32/32 | 0 | 0 | 0 | 58 | 1 | 56 | 0 | 99 | 2153 | 45 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 104.902371 | 50.343701 | 54.55867 | 32/32 | 0 | 0 | 0 | 58 | 1 | 56 | 0 | 99 | 2153 | 45 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 127.493558 | 77.235204 | 50.258354 | 32/32 | 0 | 0 | 0 | 95 | 0 | 47 | 0 | 167 | 2642 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 125.871126 | 72.917706 | 52.95342 | 32/32 | 0 | 0 | 0 | 95 | 0 | 47 | 0 | 167 | 2642 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 139.051373 | 85.968605 | 53.082768 | 32/32 | 0 | 0 | 0 | 108 | 0 | 53 | 0 | 181 | 2775 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 223.013905 | 169.92115 | 53.092755 | 32/32 | 0 | 0 | 0 | 106 | 0 | 47 | 0 | 346 | 3417 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 156.854816 | 156.854816 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 992 | 0 | 0 | 0 | completed |
| legacy-shorikov | 17.96792 | 17.96792 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 960 | 0 | completed |
| legacy-goranov | 27.437667 | 27.437667 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1385 | 0 | completed |
| legacy-bulaev | 2.124456 | 2.124456 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-sphere-vertices-last-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 106.033394 | 52.009295 | 54.024099 | 32/32 | 0 | 0 | 0 | 60 | 2 | 60 | 0 | 96 | 2191 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 59.703377 | 1.087022 | 58.616355 | 32/32 | 0 | 0 | 0 | 0 | 2 | 64 | 0 | 0 | 1355 | 16 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 112.421219 | 54.031781 | 58.389438 | 32/32 | 0 | 0 | 0 | 57 | 0 | 57 | 0 | 96 | 2181 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 111.992668 | 55.517322 | 56.475346 | 32/32 | 0 | 0 | 0 | 60 | 2 | 60 | 0 | 96 | 2191 | 16 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-order | 106.730419 | 50.208138 | 56.522281 | 32/32 | 0 | 0 | 0 | 55 | 2 | 54 | 0 | 95 | 2080 | 23 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 136.794077 | 67.464647 | 69.32943 | 32/32 | 0 | 0 | 0 | 55 | 2 | 54 | 0 | 95 | 2080 | 23 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 123.028345 | 70.864489 | 52.163856 | 32/32 | 0 | 0 | 0 | 95 | 0 | 47 | 0 | 167 | 2641 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 129.490482 | 77.009544 | 52.480938 | 32/32 | 0 | 0 | 0 | 95 | 0 | 47 | 0 | 167 | 2641 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 151.491153 | 92.06044 | 59.430713 | 32/32 | 0 | 0 | 0 | 113 | 0 | 56 | 0 | 184 | 2814 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 243.511924 | 185.964851 | 57.547073 | 32/32 | 0 | 0 | 0 | 106 | 0 | 47 | 0 | 346 | 3417 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 177.88531 | 177.88531 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1003 | 0 | 0 | 0 | completed |
| legacy-shorikov | 14.41701 | 14.41701 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 947 | 0 | completed |
| legacy-goranov | 24.41176 | 24.41176 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 2.65323 | 2.65323 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-affine-slice-shuffled-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 145.99109 | 53.777556 | 92.213534 | 64/64 | 0 | 0 | 0 | 28 | 0 | 28 | 0 | 96 | 2859 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 133.811192 | 52.412633 | 81.398559 | 64/64 | 0 | 0 | 0 | 28 | 0 | 28 | 0 | 96 | 2859 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 131.466523 | 49.068175 | 82.398348 | 64/64 | 0 | 0 | 0 | 27 | 0 | 27 | 0 | 96 | 2789 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 185.935516 | 104.390708 | 81.544808 | 64/64 | 0 | 0 | 0 | 55 | 0 | 27 | 0 | 188 | 3885 | 3 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 154.513428 | 52.28538 | 102.228048 | 64/64 | 0 | 0 | 0 | 29 | 0 | 28 | 0 | 97 | 2859 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 158.235174 | 60.807301 | 97.427873 | 64/64 | 0 | 0 | 0 | 29 | 0 | 28 | 0 | 97 | 2859 | 8 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 195.925026 | 104.593389 | 91.331637 | 64/64 | 0 | 0 | 0 | 45 | 0 | 21 | 0 | 176 | 3521 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 156.320593 | 84.234077 | 72.086516 | 64/64 | 0 | 0 | 0 | 45 | 0 | 21 | 0 | 176 | 3521 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 180.669355 | 91.498072 | 89.171283 | 64/64 | 0 | 0 | 0 | 38 | 0 | 22 | 0 | 184 | 3418 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 268.160029 | 182.021707 | 86.138322 | 64/64 | 0 | 0 | 0 | 34 | 0 | 21 | 0 | 367 | 4312 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 212.146058 | 212.146058 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1061 | 0 | 0 | 0 | completed |
| legacy-shorikov | 17.293036 | 17.293036 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 991 | 0 | completed |
| legacy-goranov | 22.767887 | 22.767887 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 161 | 1546 | 0 | completed |
| legacy-bulaev | 81.203699 | 12.343259 | 68.86044 | 64/64 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1464 | 0 | 0 | 52 | 518 | 1923 | complete-epsilon |
## d8-affine-slice-vertices-first-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 138.007373 | 53.743963 | 84.26341 | 64/64 | 0 | 0 | 0 | 24 | 0 | 24 | 0 | 96 | 2741 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 149.533129 | 56.925617 | 92.607512 | 64/64 | 0 | 0 | 0 | 24 | 0 | 24 | 0 | 96 | 2741 | 21 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 139.196713 | 57.453973 | 81.74274 | 64/64 | 0 | 0 | 0 | 26 | 0 | 25 | 0 | 96 | 2763 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 189.428737 | 108.605817 | 80.82292 | 64/64 | 0 | 0 | 0 | 47 | 0 | 23 | 0 | 184 | 3686 | 21 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 153.276595 | 57.495459 | 95.781136 | 64/64 | 0 | 0 | 0 | 23 | 0 | 22 | 0 | 101 | 2670 | 77 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 171.014944 | 56.525911 | 114.489033 | 64/64 | 0 | 0 | 0 | 25 | 0 | 24 | 0 | 97 | 2741 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 207.624343 | 84.306713 | 123.31763 | 64/64 | 0 | 0 | 0 | 47 | 0 | 23 | 0 | 176 | 3412 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 316.528524 | 164.652961 | 151.875563 | 64/64 | 0 | 0 | 0 | 47 | 0 | 23 | 0 | 176 | 3412 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 248.505979 | 161.018519 | 87.48746 | 64/64 | 0 | 0 | 0 | 36 | 0 | 17 | 0 | 177 | 3141 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 381.016711 | 296.708881 | 84.30783 | 64/64 | 0 | 0 | 0 | 34 | 0 | 21 | 0 | 367 | 4312 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 140.052069 | 140.052069 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 737 | 0 | 0 | 0 | completed |
| legacy-shorikov | 21.337312 | 21.337312 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 971 | 0 | completed |
| legacy-goranov | 21.300924 | 21.300924 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1512 | 0 | completed |
| legacy-bulaev | 98.130554 | 18.89675 | 79.233804 | 64/64 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1408 | 0 | 0 | 83 | 691 | 2079 | complete-epsilon |
## d8-affine-slice-vertices-last-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 178.081216 | 82.446748 | 95.634468 | 64/64 | 0 | 0 | 0 | 29 | 0 | 29 | 0 | 96 | 2827 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 100.615743 | 1.140381 | 99.475362 | 64/64 | 0 | 0 | 0 | 0 | 0 | 31 | 0 | 0 | 1737 | 9 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 145.344492 | 59.916185 | 85.428307 | 64/64 | 0 | 0 | 0 | 29 | 0 | 29 | 0 | 96 | 2697 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43 | 185.463383 | 56.036039 | 129.427344 | 64/64 | 0 | 0 | 0 | 28 | 1 | 28 | 0 | 95 | 3509 | 9 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-order | 135.556056 | 52.8694 | 82.686656 | 64/64 | 0 | 0 | 0 | 30 | 0 | 29 | 0 | 97 | 2827 | 4 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 137.013241 | 53.181734 | 83.831507 | 64/64 | 0 | 0 | 0 | 30 | 0 | 29 | 0 | 97 | 2827 | 2 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 243.953603 | 124.555929 | 119.397674 | 64/64 | 0 | 0 | 0 | 38 | 0 | 18 | 0 | 172 | 3252 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44-paper | 182.158666 | 96.859917 | 85.298749 | 64/64 | 0 | 0 | 0 | 38 | 0 | 18 | 0 | 172 | 3252 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| grouped | 175.518431 | 95.079363 | 80.439068 | 64/64 | 0 | 0 | 0 | 28 | 0 | 27 | 0 | 188 | 3594 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| recursive | 257.823121 | 153.801459 | 104.021662 | 64/64 | 0 | 0 | 0 | 34 | 0 | 21 | 0 | 367 | 4312 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| btulshor | 270.212685 | 270.212685 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1163 | 0 | 0 | 0 | completed |
| legacy-shorikov | 45.164213 | 45.164213 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 969 | 0 | completed |
| legacy-goranov | 71.99125 | 71.99125 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1826 | 0 | completed |
| legacy-bulaev | 161.520962 | 19.376285 | 142.144677 | 64/64 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1503 | 0 | 0 | 35 | 341 | 1968 | complete-epsilon |
## d8-ill-conditioned-simplex-shuffled-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 113.002514 | 62.276219 | 50.726295 | 9/9 | 0 | 0 | 0 | 86 | 6 | 82 | 0 | 96 | 2494 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 58.047211 | 4.595189 | 53.452022 | 9/9 | 0 | 0 | 0 | 0 | 4 | 87 | 0 | 0 | 1240 | 35 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| ordered | 173.148549 | 57.07927 | 116.069279 | 9/9 | 0 | 0 | 0 | 87 | 2 | 84 | 102 | 96 | 3640 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 134.342479 | 80.655718 | 53.686761 | 9/9 | 0 | 0 | 0 | 86 | 6 | 82 | 0 | 96 | 2494 | 35 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-order | 113.849979 | 63.225303 | 50.624676 | 9/9 | 0 | 0 | 0 | 87 | 6 | 82 | 0 | 97 | 2494 | 33 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 111.861923 | 61.276848 | 50.585075 | 9/9 | 0 | 0 | 0 | 87 | 6 | 82 | 0 | 97 | 2494 | 33 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 96.910133 | 73.288497 | 23.621636 | 9/9 | 0 | 0 | 0 | 76 | 4 | 36 | 0 | 133 | 1692 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 95.774081 | 71.492997 | 24.281084 | 9/9 | 0 | 0 | 0 | 76 | 4 | 36 | 0 | 133 | 1692 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 158.185025 | 113.391674 | 44.793351 | 9/9 | 0 | 0 | 0 | 99 | 2 | 80 | 0 | 186 | 3415 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| recursive | 248.507445 | 166.649325 | 81.85812 | 9/9 | 0 | 0 | 0 | 159 | 1 | 77 | 95 | 360 | 5102 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| btulshor | 107.211419 | 107.211419 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 601 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.163281 | 8.163281 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 605 | 0 | completed |
| legacy-goranov | 16.449973 | 16.449973 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 1077 | 0 | completed |
| legacy-bulaev | 0.989663 | 0.989663 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 36 | 244 | completed |
## d8-ill-conditioned-simplex-vertices-first-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 113.090795 | 63.896345 | 49.19445 | 9/9 | 0 | 0 | 0 | 81 | 4 | 79 | 0 | 96 | 2400 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| basis | 4.784741 | 4.784741 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 260.804397 | 100.012517 | 160.79188 | 9/9 | 0 | 0 | 0 | 82 | 5 | 79 | 97 | 96 | 3517 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 10.308411 | 10.308411 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 8 | 9 | 0 | 0 | 0 | 0 | complete |
| a43-order | 125.86882 | 70.641273 | 55.227547 | 9/9 | 0 | 0 | 0 | 82 | 4 | 79 | 0 | 97 | 2400 | 33 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43-tie | 125.062983 | 70.702455 | 54.360528 | 9/9 | 0 | 0 | 0 | 82 | 4 | 79 | 0 | 97 | 2400 | 9 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44 | 89.054296 | 62.059009 | 26.995287 | 9/9 | 0 | 0 | 0 | 80 | 6 | 38 | 0 | 134 | 1764 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 86.172612 | 60.8733 | 25.299312 | 9/9 | 0 | 0 | 0 | 80 | 6 | 38 | 0 | 134 | 1764 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 146.685319 | 98.668686 | 48.016633 | 9/9 | 0 | 0 | 0 | 94 | 3 | 76 | 0 | 180 | 3083 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| recursive | 286.073958 | 198.496472 | 87.577486 | 9/9 | 0 | 0 | 0 | 159 | 1 | 77 | 95 | 360 | 5102 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| btulshor | 107.631589 | 107.631589 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 587 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.546294 | 8.546294 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 596 | 0 | completed |
| legacy-goranov | 16.361762 | 16.361762 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1041 | 0 | completed |
| legacy-bulaev | 0.201774 | 0.201774 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
## d8-ill-conditioned-simplex-vertices-last-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 126.419595 | 66.484762 | 59.934833 | 9/9 | 0 | 0 | 0 | 86 | 0 | 83 | 0 | 96 | 2418 | 0 | 0 | 0 | 0 | 0 | complete-epsilon |
| basis | 134.202656 | 84.81195 | 49.390706 | 9/9 | 0 | 0 | 0 | 86 | 0 | 83 | 0 | 96 | 2418 | 16 | 0 | 0 | 0 | 0 | complete-epsilon |
| ordered | 164.588356 | 69.994256 | 94.5941 | 9/9 | 0 | 0 | 0 | 82 | 5 | 79 | 97 | 96 | 3517 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a43 | 165.814364 | 120.067179 | 45.747185 | 9/9 | 0 | 0 | 0 | 170 | 0 | 82 | 0 | 188 | 3720 | 16 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-order | 106.586333 | 60.501322 | 46.085011 | 9/9 | 0 | 0 | 0 | 88 | 0 | 83 | 0 | 98 | 2418 | 34 | 0 | 0 | 0 | 0 | complete-epsilon |
| a43-tie | 114.795849 | 63.313583 | 51.482266 | 9/9 | 0 | 0 | 0 | 87 | 0 | 83 | 0 | 97 | 2418 | 6 | 0 | 0 | 0 | 0 | complete-epsilon |
| a44 | 133.157189 | 101.839586 | 31.317603 | 9/9 | 0 | 0 | 0 | 80 | 6 | 38 | 0 | 134 | 1764 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| a44-paper | 90.465805 | 62.841171 | 27.624634 | 9/9 | 0 | 0 | 0 | 80 | 6 | 38 | 0 | 134 | 1764 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| grouped | 337.877915 | 238.706716 | 99.171199 | 9/9 | 0 | 0 | 0 | 100 | 4 | 80 | 0 | 189 | 3454 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| recursive | 294.073667 | 206.09452 | 87.979147 | 9/9 | 0 | 0 | 0 | 159 | 1 | 77 | 95 | 360 | 5102 | 0 | 0 | 0 | 0 | 0 | incomplete-epsilon |
| btulshor | 106.662949 | 106.662949 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 619 | 0 | 0 | 0 | completed |
| legacy-shorikov | 10.167049 | 10.167049 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 607 | 0 | completed |
| legacy-goranov | 16.647276 | 16.647276 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1056 | 0 | completed |
| legacy-bulaev | 6.010678 | 0.936163 | 5.074515 | 9/9 | 0 | 0 | 0 | 0 | 1 | 5 | 0 | 0 | 92 | 0 | 0 | 10 | 77 | 438 | incomplete-epsilon |

## Files

- `datasets.csv` and `datasets/*.csv`: generated point sets and ground-truth labels.
- `raw_results.csv`: every measured repetition.
- `summary.csv`: median timing and quality/work aggregates.
