# Hull reducer benchmark

Deterministic finite-binary64 point-cloud benchmark. Timing excludes dataset generation, registration, and workspace creation; it includes reduction, LP/phase-I work, and exact certificate checks performed by the reducer, and optional epsilon cleanup.

- Dimensions: 3 4 5 6 8
- Target points: 96
- Repetitions: 1
- Warmups: 0
- Per-run timeout: 30000 ms
- Epsilon finish: disabled
- Master seed: 20261129

Quality is measured against constructed ground truth: `missing` counts true extreme coordinates absent from the output, `extra` counts retained non-extreme coordinates, and `dups` counts repeated retained coordinates. `minimal` requires the exact unique extreme coordinate set. BTULSHOR and the legacy Shorikov-school entries have no exact deletion certificates; their quality is therefore reported independently. `certificates_valid` covers native reducer deletions only; `epsilon_removals` counts additional tolerance-only deletions. The two A44 provider IDs share one implementation.

## Aggregate

`finished` counts complete reducer phases and completed approximate runs; it does not imply minimality. Times are medians of per-dataset median runtimes. Work columns are totals.

| algorithm | datasets | finished | minimal | lost vertices | median ms | native ms | finish ms | mean retained | mean extra | epsilon removed | epsilon fallback | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lp | 90 | 0 | 0 | 0 | 49.300817 | 49.300817 | 0 | 91.11111111 | 59.3 | 0 | 0 | 79877 | 0 | 0 | 0 | 0 | 0 |
| basis | 90 | 79 | 10 | 0 | 1.3910435 | 1.3910435 | 0 | 85.64444444 | 51.1 | 0 | 0 | 14314 | 1062 | 0 | 0 | 0 | 0 |
| ordered | 90 | 0 | 0 | 0 | 50.502972 | 50.502972 | 0 | 91.5 | 58.93333333 | 0 | 0 | 79215 | 0 | 0 | 0 | 0 | 0 |
| a43 | 90 | 10 | 10 | 0 | 48.1433595 | 48.1433595 | 0 | 77.86666667 | 47.77777778 | 0 | 0 | 82183 | 1062 | 0 | 0 | 0 | 0 |
| a43-order | 90 | 1 | 1 | 0 | 51.0312915 | 51.0312915 | 0 | 86.68888889 | 56.16666667 | 0 | 0 | 77170 | 21910 | 0 | 0 | 0 | 0 |
| a43-tie | 90 | 0 | 1 | 0 | 52.0178805 | 52.0178805 | 0 | 86.24444444 | 55.93333333 | 0 | 0 | 76694 | 14036 | 0 | 0 | 0 | 0 |
| a44 | 90 | 53 | 53 | 0 | 31.788105 | 31.788105 | 0 | 41.84444444 | 15.33333333 | 0 | 0 | 89840 | 0 | 0 | 0 | 0 | 0 |
| a44-paper | 90 | 53 | 53 | 0 | 42.926091 | 42.926091 | 0 | 41.84444444 | 15.33333333 | 0 | 0 | 89840 | 0 | 0 | 0 | 0 | 0 |
| grouped | 90 | 27 | 27 | 0 | 76.754701 | 76.754701 | 0 | 64.87777778 | 36.82222222 | 0 | 0 | 117932 | 0 | 0 | 0 | 0 | 0 |
| recursive | 90 | 0 | 0 | 0 | 142.06233 | 142.06233 | 0 | 75.53333333 | 49.36666667 | 0 | 0 | 215208 | 0 | 0 | 0 | 0 | 0 |
| btulshor | 90 | 90 | 90 | 0 | 95.002744 | 95.002744 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 62220 | 0 | 0 | 0 |
| legacy-shorikov | 90 | 90 | 90 | 0 | 6.667503 | 6.667503 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 0 | 9144 | 61051 | 0 |
| legacy-goranov | 90 | 90 | 90 | 0 | 10.5665035 | 10.5665035 | 0 | 24.86666667 | 0 | 0 | 0 | 0 | 0 | 0 | 15258 | 107175 | 0 |
| legacy-bulaev | 90 | 90 | 50 | 0 | 0.7818815 | 0.7818815 | 0 | 25.71111111 | 0.8333333333 | 0 | 0 | 0 | 0 | 0 | 1877 | 18649 | 49646 |

Invalid exact-certificate results: 0.

### Minimal outputs by family

| algorithm | simplex | cube | crosspolytope | sphere | affine-slice | ill-conditioned-simplex |
|---|---:|---:|---:|---:|---:|---:|
| lp | 0/15 | 0/15 | 0/15 | 0/15 | 0/15 | 0/15 |
| basis | 5/15 | 0/15 | 0/15 | 0/15 | 0/15 | 5/15 |
| ordered | 0/15 | 0/15 | 0/15 | 0/15 | 0/15 | 0/15 |
| a43 | 5/15 | 0/15 | 0/15 | 0/15 | 0/15 | 5/15 |
| a43-order | 0/15 | 1/15 | 0/15 | 0/15 | 0/15 | 0/15 |
| a43-tie | 0/15 | 1/15 | 0/15 | 0/15 | 0/15 | 0/15 |
| a44 | 15/15 | 8/15 | 15/15 | 0/15 | 9/15 | 6/15 |
| a44-paper | 15/15 | 8/15 | 15/15 | 0/15 | 9/15 | 6/15 |
| grouped | 5/15 | 4/15 | 15/15 | 0/15 | 3/15 | 0/15 |
| recursive | 0/15 | 0/15 | 0/15 | 0/15 | 0/15 | 0/15 |
| btulshor | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-shorikov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-goranov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-bulaev | 9/15 | 7/15 | 4/15 | 15/15 | 6/15 | 9/15 |

## d3-simplex-shuffled-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 51.185328 | 51.185328 | 0 | 79/4 | 0 | 64 | 11 | 75 | 0 | 0 | 0 | 96 | 544 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.169644 | 1.169644 | 0 | 94/4 | 0 | 70 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 54.197965 | 54.197965 | 0 | 82/4 | 0 | 65 | 13 | 78 | 0 | 0 | 0 | 96 | 563 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 52.557375 | 52.557375 | 0 | 79/4 | 0 | 64 | 11 | 76 | 0 | 0 | 0 | 94 | 523 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 43.528129 | 43.528129 | 0 | 67/4 | 0 | 58 | 5 | 66 | 0 | 0 | 0 | 89 | 485 | 46 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 38.303667 | 38.303667 | 0 | 79/4 | 0 | 64 | 11 | 77 | 0 | 0 | 0 | 98 | 544 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 19.935077 | 19.935077 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.061135 | 23.061135 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 105.448106 | 105.448106 | 0 | 72/4 | 0 | 62 | 6 | 124 | 0 | 0 | 0 | 171 | 921 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 94.615609 | 94.615609 | 0 | 43/4 | 0 | 38 | 1 | 110 | 0 | 0 | 0 | 259 | 1023 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 59.390928 | 59.390928 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 384 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.519549 | 3.519549 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 384 | 0 | completed |
| legacy-goranov | 4.913456 | 4.913456 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 142 | 580 | 0 | completed |
| legacy-bulaev | 0.150579 | 0.150579 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-simplex-vertices-first-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 35.902918 | 35.902918 | 0 | 81/4 | 0 | 63 | 14 | 78 | 0 | 0 | 0 | 96 | 571 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.712389 | 0.712389 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 34.284329 | 34.284329 | 0 | 82/4 | 0 | 67 | 11 | 78 | 0 | 0 | 0 | 96 | 540 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 1.480441 | 1.480441 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 4 | 0 | 0 | 0 | 0 | complete |
| a43-order | 38.054191 | 38.054191 | 0 | 81/4 | 0 | 63 | 14 | 79 | 0 | 0 | 0 | 97 | 571 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 38.454456 | 38.454456 | 0 | 77/4 | 0 | 62 | 11 | 74 | 0 | 0 | 0 | 96 | 505 | 50 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 20.493533 | 20.493533 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 350 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 20.741403 | 20.741403 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 350 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 23.403431 | 23.403431 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 351 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 73.256942 | 73.256942 | 0 | 43/4 | 0 | 38 | 1 | 110 | 0 | 0 | 0 | 259 | 1023 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 55.074063 | 55.074063 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.636465 | 3.636465 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 381 | 0 | completed |
| legacy-goranov | 3.270492 | 3.270492 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 471 | 0 | completed |
| legacy-bulaev | 0.121595 | 0.121595 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-simplex-vertices-last-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 37.213363 | 37.213363 | 0 | 84/4 | 0 | 68 | 12 | 81 | 0 | 0 | 0 | 96 | 576 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.680331 | 0.680331 | 0 | 92/4 | 0 | 68 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 35.69374 | 35.69374 | 0 | 78/4 | 0 | 64 | 10 | 74 | 0 | 0 | 0 | 96 | 546 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 35.625296 | 35.625296 | 0 | 77/4 | 0 | 64 | 9 | 74 | 0 | 0 | 0 | 92 | 549 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 37.048606 | 37.048606 | 0 | 84/4 | 0 | 68 | 12 | 83 | 0 | 0 | 0 | 98 | 576 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 36.57801 | 36.57801 | 0 | 66/4 | 0 | 57 | 5 | 73 | 0 | 0 | 0 | 96 | 430 | 141 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 20.275208 | 20.275208 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.597456 | 21.597456 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 59.054988 | 59.054988 | 0 | 68/4 | 0 | 59 | 5 | 119 | 0 | 0 | 0 | 173 | 875 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 75.5039 | 75.5039 | 0 | 43/4 | 0 | 38 | 1 | 110 | 0 | 0 | 0 | 259 | 1023 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 58.442403 | 58.442403 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 383 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.585831 | 2.585831 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 380 | 0 | completed |
| legacy-goranov | 4.399698 | 4.399698 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 141 | 574 | 0 | completed |
| legacy-bulaev | 0.144783 | 0.144783 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-cube-shuffled-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 34.833077 | 34.833077 | 0 | 75/8 | 0 | 57 | 10 | 67 | 0 | 0 | 0 | 96 | 511 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.582482 | 0.582482 | 0 | 92/8 | 0 | 63 | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 33.447411 | 33.447411 | 0 | 78/8 | 0 | 59 | 11 | 70 | 0 | 0 | 0 | 96 | 509 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 33.24515 | 33.24515 | 0 | 71/8 | 0 | 53 | 10 | 63 | 0 | 0 | 0 | 92 | 477 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 36.353049 | 36.353049 | 0 | 63/8 | 0 | 46 | 9 | 67 | 0 | 0 | 0 | 97 | 407 | 205 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 35.255761 | 35.255761 | 0 | 75/8 | 0 | 57 | 10 | 70 | 0 | 0 | 0 | 99 | 511 | 27 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 27.860889 | 27.860889 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.150815 | 22.150815 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 55.857481 | 55.857481 | 0 | 61/8 | 0 | 46 | 7 | 100 | 0 | 0 | 0 | 167 | 833 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 60.361801 | 60.361801 | 0 | 23/8 | 0 | 15 | 0 | 54 | 0 | 0 | 0 | 226 | 868 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 72.004605 | 72.004605 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 506 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.104406 | 4.104406 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 470 | 0 | completed |
| legacy-goranov | 4.001738 | 4.001738 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130 | 587 | 0 | completed |
| legacy-bulaev | 0.41577 | 0.41577 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 48 | 442 | completed |
## d3-cube-vertices-first-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 33.923874 | 33.923874 | 0 | 80/8 | 0 | 59 | 13 | 72 | 0 | 0 | 0 | 96 | 538 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.377147 | 0.377147 | 0 | 65/8 | 0 | 42 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 33.029686 | 33.029686 | 0 | 75/8 | 0 | 57 | 10 | 67 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 24.764583 | 24.764583 | 0 | 52/8 | 0 | 38 | 6 | 44 | 0 | 0 | 0 | 65 | 355 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 14.930058 | 14.930058 | 0 | 10/8 | 0 | 2 | 0 | 5 | 0 | 0 | 0 | 43 | 64 | 191 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 11.531266 | 11.531266 | 0 | 9/8 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 38 | 54 | 192 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.104084 | 25.104084 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.085933 | 21.085933 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 24.851047 | 24.851047 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 366 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 57.91328 | 57.91328 | 0 | 23/8 | 0 | 15 | 0 | 54 | 0 | 0 | 0 | 226 | 868 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 55.940033 | 55.940033 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 381 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.20875 | 4.20875 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 475 | 0 | completed |
| legacy-goranov | 3.217971 | 3.217971 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 534 | 0 | completed |
| legacy-bulaev | 0.499999 | 0.499999 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 394 | completed |
## d3-cube-vertices-last-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.60575 | 30.60575 | 0 | 71/8 | 0 | 55 | 8 | 63 | 0 | 0 | 0 | 96 | 486 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.645829 | 0.645829 | 0 | 89/8 | 0 | 63 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 31.671259 | 31.671259 | 0 | 76/8 | 0 | 58 | 10 | 69 | 0 | 0 | 0 | 96 | 525 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 28.330227 | 28.330227 | 0 | 73/8 | 0 | 55 | 10 | 65 | 0 | 0 | 0 | 89 | 481 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 32.227411 | 32.227411 | 0 | 79/8 | 0 | 59 | 12 | 73 | 0 | 0 | 0 | 94 | 492 | 26 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 32.919406 | 32.919406 | 0 | 69/8 | 0 | 50 | 11 | 62 | 0 | 0 | 0 | 95 | 489 | 26 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.600453 | 24.600453 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 392 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.746078 | 22.746078 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 392 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 55.344072 | 55.344072 | 0 | 65/8 | 0 | 49 | 8 | 98 | 0 | 0 | 0 | 176 | 901 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 62.161421 | 62.161421 | 0 | 23/8 | 0 | 15 | 0 | 54 | 0 | 0 | 0 | 226 | 868 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 80.651397 | 80.651397 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 560 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.881822 | 2.881822 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 455 | 0 | completed |
| legacy-goranov | 5.560891 | 5.560891 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148 | 726 | 0 | completed |
| legacy-bulaev | 0.640801 | 0.640801 | 0 | 11/8 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 49 | 481 | completed |
## d3-crosspolytope-shuffled-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 36.669644 | 36.669644 | 0 | 91/6 | 0 | 80 | 5 | 85 | 0 | 0 | 0 | 96 | 520 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.934905 | 0.934905 | 0 | 96/6 | 0 | 83 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 36.585554 | 36.585554 | 0 | 94/6 | 0 | 83 | 5 | 88 | 0 | 0 | 0 | 96 | 549 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 40.359956 | 40.359956 | 0 | 91/6 | 0 | 80 | 5 | 85 | 0 | 0 | 0 | 96 | 520 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 42.359183 | 42.359183 | 0 | 91/6 | 0 | 80 | 5 | 92 | 0 | 0 | 0 | 103 | 506 | 60 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 45.080159 | 45.080159 | 0 | 90/6 | 0 | 79 | 5 | 97 | 0 | 0 | 0 | 108 | 498 | 128 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 23.123994 | 23.123994 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.924383 | 23.924383 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 363 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 22.308449 | 22.308449 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 367 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 116.340807 | 116.340807 | 0 | 83/6 | 0 | 76 | 1 | 225 | 0 | 0 | 0 | 349 | 1660 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 59.282743 | 59.282743 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 389 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.003626 | 3.003626 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 387 | 0 | completed |
| legacy-goranov | 7.396409 | 7.396409 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 739 | 0 | completed |
| legacy-bulaev | 0.227615 | 0.227615 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-crosspolytope-vertices-first-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 49.753428 | 49.753428 | 0 | 91/6 | 0 | 81 | 4 | 85 | 0 | 0 | 0 | 96 | 563 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.900124 | 0.900124 | 0 | 52/6 | 0 | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 51.845755 | 51.845755 | 0 | 93/6 | 0 | 82 | 5 | 87 | 0 | 0 | 0 | 96 | 506 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 24.753547 | 24.753547 | 0 | 52/6 | 0 | 46 | 0 | 46 | 0 | 0 | 0 | 52 | 288 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 16.059194 | 16.059194 | 0 | 22/6 | 0 | 16 | 0 | 32 | 0 | 0 | 0 | 52 | 88 | 168 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 13.911901 | 13.911901 | 0 | 15/6 | 0 | 9 | 0 | 19 | 0 | 0 | 0 | 42 | 57 | 160 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 20.364814 | 20.364814 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 21.63999 | 21.63999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 23.392536 | 23.392536 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 315 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 121.318238 | 121.318238 | 0 | 83/6 | 0 | 76 | 1 | 225 | 0 | 0 | 0 | 349 | 1660 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 57.195444 | 57.195444 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 378 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.855489 | 3.855489 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 389 | 0 | completed |
| legacy-goranov | 7.672286 | 7.672286 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.275597 | 0.275597 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-crosspolytope-vertices-last-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 39.430778 | 39.430778 | 0 | 92/6 | 0 | 81 | 5 | 87 | 0 | 0 | 0 | 96 | 564 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.232921 | 1.232921 | 0 | 95/6 | 0 | 83 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 38.546159 | 38.546159 | 0 | 92/6 | 0 | 81 | 5 | 86 | 0 | 0 | 0 | 96 | 554 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 36.564461 | 36.564461 | 0 | 90/6 | 0 | 79 | 5 | 84 | 0 | 0 | 0 | 95 | 517 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 43.743034 | 43.743034 | 0 | 89/6 | 0 | 78 | 5 | 86 | 0 | 0 | 0 | 98 | 538 | 66 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 39.410663 | 39.410663 | 0 | 89/6 | 0 | 78 | 5 | 86 | 0 | 0 | 0 | 98 | 531 | 65 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 22.071614 | 22.071614 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.417262 | 22.417262 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 29.645213 | 29.645213 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 316 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 132.445678 | 132.445678 | 0 | 83/6 | 0 | 76 | 1 | 225 | 0 | 0 | 0 | 349 | 1660 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 60.5084 | 60.5084 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 386 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.042109 | 3.042109 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 378 | 0 | completed |
| legacy-goranov | 5.077934 | 5.077934 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.134097 | 0.134097 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
## d3-sphere-shuffled-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 36.939932 | 36.939932 | 0 | 88/32 | 0 | 46 | 10 | 57 | 0 | 0 | 0 | 96 | 494 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.548398 | 1.548398 | 0 | 96/32 | 0 | 46 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 43.467576 | 43.467576 | 0 | 93/32 | 0 | 46 | 15 | 61 | 0 | 0 | 0 | 96 | 485 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 37.995314 | 37.995314 | 0 | 88/32 | 0 | 46 | 10 | 57 | 0 | 0 | 0 | 96 | 494 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 79.15112 | 79.15112 | 0 | 88/32 | 0 | 46 | 10 | 117 | 0 | 0 | 0 | 187 | 455 | 878 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 78.811968 | 78.811968 | 0 | 88/32 | 0 | 46 | 10 | 117 | 0 | 0 | 0 | 187 | 455 | 878 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 67.60358 | 67.60358 | 0 | 88/32 | 0 | 45 | 11 | 113 | 0 | 0 | 0 | 181 | 896 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 65.864444 | 65.864444 | 0 | 88/32 | 0 | 45 | 11 | 113 | 0 | 0 | 0 | 181 | 896 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 66.730206 | 66.730206 | 0 | 89/32 | 0 | 46 | 11 | 114 | 0 | 0 | 0 | 183 | 878 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 115.431674 | 115.431674 | 0 | 82/32 | 0 | 43 | 7 | 165 | 0 | 0 | 0 | 355 | 1623 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 72.224817 | 72.224817 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.955503 | 3.955503 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 6.399066 | 6.399066 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 749 | 0 | completed |
| legacy-bulaev | 0.855425 | 0.855425 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 287 | completed |
## d3-sphere-vertices-first-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 40.500338 | 40.500338 | 0 | 91/32 | 0 | 46 | 13 | 60 | 0 | 0 | 0 | 96 | 474 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.319456 | 1.319456 | 0 | 95/32 | 0 | 46 | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 41.267832 | 41.267832 | 0 | 93/32 | 0 | 45 | 16 | 61 | 0 | 0 | 0 | 96 | 480 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 45.4066 | 45.4066 | 0 | 92/32 | 0 | 46 | 14 | 60 | 0 | 0 | 0 | 95 | 489 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 49.448707 | 49.448707 | 0 | 89/32 | 0 | 46 | 11 | 58 | 0 | 0 | 0 | 109 | 465 | 129 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 51.954779 | 51.954779 | 0 | 89/32 | 0 | 46 | 11 | 58 | 0 | 0 | 0 | 109 | 465 | 129 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 69.752201 | 69.752201 | 0 | 88/32 | 0 | 45 | 11 | 113 | 0 | 0 | 0 | 180 | 907 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 75.321194 | 75.321194 | 0 | 88/32 | 0 | 45 | 11 | 113 | 0 | 0 | 0 | 180 | 907 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 69.839643 | 69.839643 | 0 | 89/32 | 0 | 46 | 11 | 116 | 0 | 0 | 0 | 185 | 900 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 137.05532 | 137.05532 | 0 | 82/32 | 0 | 43 | 7 | 165 | 0 | 0 | 0 | 355 | 1623 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 72.355422 | 72.355422 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.495519 | 5.495519 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.063826 | 5.063826 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 0.887762 | 0.887762 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
## d3-sphere-vertices-last-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 44.831172 | 44.831172 | 0 | 90/32 | 0 | 46 | 12 | 58 | 0 | 0 | 0 | 96 | 478 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.189479 | 1.189479 | 0 | 94/32 | 0 | 46 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 37.020599 | 37.020599 | 0 | 93/32 | 0 | 45 | 16 | 61 | 0 | 0 | 0 | 96 | 480 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 38.805552 | 38.805552 | 0 | 90/32 | 0 | 46 | 12 | 59 | 0 | 0 | 0 | 94 | 467 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 90.792387 | 90.792387 | 0 | 81/32 | 0 | 46 | 3 | 100 | 0 | 0 | 0 | 177 | 444 | 1237 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 95.096472 | 95.096472 | 0 | 81/32 | 0 | 46 | 3 | 100 | 0 | 0 | 0 | 177 | 444 | 1233 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 103.121529 | 103.121529 | 0 | 88/32 | 0 | 45 | 11 | 113 | 0 | 0 | 0 | 180 | 907 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 78.94774 | 78.94774 | 0 | 88/32 | 0 | 45 | 11 | 113 | 0 | 0 | 0 | 180 | 907 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 74.586455 | 74.586455 | 0 | 89/32 | 0 | 46 | 11 | 116 | 0 | 0 | 0 | 185 | 900 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 140.330492 | 140.330492 | 0 | 82/32 | 0 | 43 | 7 | 165 | 0 | 0 | 0 | 355 | 1623 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 88.88165 | 88.88165 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.975896 | 3.975896 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.898648 | 5.898648 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 0.909413 | 0.909413 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
## d3-affine-slice-shuffled-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.993303 | 30.993303 | 0 | 55/4 | 0 | 20 | 31 | 51 | 0 | 0 | 0 | 96 | 300 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.318898 | 0.318898 | 0 | 78/4 | 0 | 20 | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 29.219107 | 29.219107 | 0 | 56/4 | 0 | 19 | 33 | 52 | 0 | 0 | 0 | 96 | 267 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 20.53502 | 20.53502 | 0 | 44/4 | 0 | 18 | 22 | 41 | 0 | 0 | 0 | 78 | 250 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 20.623231 | 20.623231 | 0 | 37/4 | 0 | 16 | 17 | 37 | 0 | 0 | 0 | 70 | 200 | 35 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 18.176525 | 18.176525 | 0 | 27/4 | 0 | 14 | 9 | 28 | 0 | 0 | 0 | 58 | 157 | 45 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 20.697332 | 20.697332 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 277 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.222261 | 23.222261 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 277 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 34.342368 | 34.342368 | 0 | 25/4 | 0 | 16 | 5 | 41 | 0 | 0 | 0 | 129 | 419 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 45.247709 | 45.247709 | 0 | 22/4 | 0 | 15 | 3 | 64 | 0 | 0 | 0 | 185 | 414 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 52.65711 | 52.65711 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 343 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.833282 | 2.833282 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.448172 | 2.448172 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 116 | 402 | 0 | completed |
| legacy-bulaev | 0.099105 | 0.099105 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
## d3-affine-slice-vertices-first-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.165324 | 31.165324 | 0 | 53/4 | 0 | 20 | 29 | 49 | 0 | 0 | 0 | 96 | 310 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.665455 | 0.665455 | 0 | 40/4 | 0 | 9 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | complete |
| ordered | 32.55057 | 32.55057 | 0 | 56/4 | 0 | 21 | 31 | 52 | 0 | 0 | 0 | 96 | 298 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 12.222702 | 12.222702 | 0 | 22/4 | 0 | 9 | 9 | 18 | 0 | 0 | 0 | 40 | 109 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 22.075106 | 22.075106 | 0 | 47/4 | 0 | 19 | 24 | 44 | 0 | 0 | 0 | 84 | 237 | 22 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 28.253051 | 28.253051 | 0 | 47/4 | 0 | 19 | 24 | 44 | 0 | 0 | 0 | 84 | 237 | 27 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 28.681043 | 28.681043 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 278 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 33.530455 | 33.530455 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 278 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 40.038193 | 40.038193 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 295 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 59.169947 | 59.169947 | 0 | 22/4 | 0 | 15 | 3 | 64 | 0 | 0 | 0 | 185 | 414 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 46.203079 | 46.203079 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 285 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.002927 | 3.002927 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.060968 | 2.060968 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 358 | 0 | completed |
| legacy-bulaev | 0.105741 | 0.105741 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 158 | completed |
## d3-affine-slice-vertices-last-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 29.696617 | 29.696617 | 0 | 57/4 | 0 | 20 | 33 | 53 | 0 | 0 | 0 | 96 | 294 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.99476 | 0.99476 | 0 | 80/4 | 0 | 21 | 55 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 29.163233 | 29.163233 | 0 | 56/4 | 0 | 19 | 33 | 52 | 0 | 0 | 0 | 96 | 319 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 26.466003 | 26.466003 | 0 | 41/4 | 0 | 20 | 17 | 37 | 0 | 0 | 0 | 80 | 226 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 28.365078 | 28.365078 | 0 | 51/4 | 0 | 18 | 29 | 48 | 0 | 0 | 0 | 92 | 277 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 23.382059 | 23.382059 | 0 | 49/4 | 0 | 19 | 26 | 48 | 0 | 0 | 0 | 81 | 231 | 15 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 20.510785 | 20.510785 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 280 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.465936 | 25.465936 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 280 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 35.916397 | 35.916397 | 0 | 33/4 | 0 | 15 | 14 | 59 | 0 | 0 | 0 | 140 | 409 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 49.977132 | 49.977132 | 0 | 22/4 | 0 | 15 | 3 | 64 | 0 | 0 | 0 | 185 | 414 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 53.919085 | 53.919085 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 346 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.986096 | 2.986096 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 338 | 0 | completed |
| legacy-goranov | 2.941676 | 2.941676 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 119 | 417 | 0 | completed |
| legacy-bulaev | 0.210853 | 0.210853 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
## d3-ill-conditioned-simplex-shuffled-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 36.226356 | 36.226356 | 0 | 74/4 | 0 | 53 | 17 | 70 | 0 | 0 | 0 | 96 | 473 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.883571 | 0.883571 | 0 | 93/4 | 0 | 60 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 38.106084 | 38.106084 | 0 | 70/4 | 0 | 48 | 18 | 66 | 0 | 0 | 0 | 96 | 415 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 34.196468 | 34.196468 | 0 | 66/4 | 0 | 51 | 11 | 62 | 0 | 0 | 0 | 93 | 410 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 33.316667 | 33.316667 | 0 | 64/4 | 0 | 48 | 12 | 61 | 0 | 0 | 0 | 93 | 437 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 43.075972 | 43.075972 | 0 | 46/4 | 0 | 38 | 4 | 85 | 0 | 0 | 0 | 117 | 262 | 609 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 21.910558 | 21.910558 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.283017 | 26.283017 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 54.765221 | 54.765221 | 0 | 55/4 | 0 | 46 | 5 | 85 | 0 | 0 | 0 | 159 | 729 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 82.609627 | 82.609627 | 0 | 42/4 | 0 | 35 | 3 | 106 | 0 | 0 | 0 | 254 | 933 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 53.38193 | 53.38193 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.385731 | 3.385731 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 4.510467 | 4.510467 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 519 | 0 | completed |
| legacy-bulaev | 0.142338 | 0.142338 | 0 | 5/4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 8 | 142 | completed |
## d3-ill-conditioned-simplex-vertices-first-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 48.336962 | 48.336962 | 0 | 65/4 | 0 | 48 | 13 | 61 | 0 | 0 | 0 | 96 | 444 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.826927 | 1.826927 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 39.601471 | 39.601471 | 0 | 78/4 | 0 | 55 | 19 | 74 | 0 | 0 | 0 | 96 | 419 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 3.126897 | 3.126897 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 3 | 4 | 0 | 0 | 0 | 0 | complete |
| a43-order | 42.829709 | 42.829709 | 0 | 65/4 | 0 | 48 | 13 | 78 | 0 | 0 | 0 | 113 | 432 | 150 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 38.73557 | 38.73557 | 0 | 65/4 | 0 | 48 | 13 | 62 | 0 | 0 | 0 | 97 | 444 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.795522 | 24.795522 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.244537 | 25.244537 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 59.727077 | 59.727077 | 0 | 55/4 | 0 | 42 | 9 | 92 | 0 | 0 | 0 | 163 | 867 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 87.857836 | 87.857836 | 0 | 42/4 | 0 | 35 | 3 | 106 | 0 | 0 | 0 | 254 | 933 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 52.224368 | 52.224368 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 316 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.837891 | 2.837891 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 320 | 0 | completed |
| legacy-goranov | 4.104755 | 4.104755 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 511 | 0 | completed |
| legacy-bulaev | 0.245774 | 0.245774 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
## d3-ill-conditioned-simplex-vertices-last-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 47.896328 | 47.896328 | 0 | 72/4 | 0 | 51 | 17 | 68 | 0 | 0 | 0 | 96 | 418 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.173276 | 1.173276 | 0 | 93/4 | 0 | 60 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 46.979721 | 46.979721 | 0 | 78/4 | 0 | 55 | 19 | 74 | 0 | 0 | 0 | 96 | 419 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 49.317753 | 49.317753 | 0 | 63/4 | 0 | 48 | 11 | 59 | 0 | 0 | 0 | 93 | 422 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 35.03534 | 35.03534 | 0 | 33/4 | 0 | 25 | 4 | 63 | 0 | 0 | 0 | 102 | 190 | 526 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 31.016141 | 31.016141 | 0 | 23/4 | 0 | 19 | 0 | 43 | 0 | 0 | 0 | 83 | 128 | 530 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 31.895452 | 31.895452 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 30.173357 | 30.173357 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 58.208502 | 58.208502 | 0 | 57/4 | 0 | 44 | 9 | 90 | 0 | 0 | 0 | 162 | 779 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 88.064429 | 88.064429 | 0 | 42/4 | 0 | 35 | 3 | 106 | 0 | 0 | 0 | 254 | 933 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 53.660181 | 53.660181 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.640724 | 3.640724 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 4.624659 | 4.624659 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 518 | 0 | completed |
| legacy-bulaev | 0.251012 | 0.251012 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 17 | 202 | completed |
## d4-simplex-shuffled-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 48.848206 | 48.848206 | 0 | 87/5 | 0 | 77 | 5 | 82 | 0 | 0 | 0 | 96 | 789 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.599803 | 0.599803 | 0 | 88/5 | 0 | 74 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 47.767261 | 47.767261 | 0 | 90/5 | 0 | 80 | 5 | 85 | 0 | 0 | 0 | 96 | 733 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 41.477428 | 41.477428 | 0 | 82/5 | 0 | 72 | 5 | 77 | 0 | 0 | 0 | 88 | 711 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 51.353787 | 51.353787 | 0 | 87/5 | 0 | 77 | 5 | 83 | 0 | 0 | 0 | 97 | 789 | 12 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 46.776552 | 46.776552 | 0 | 87/5 | 0 | 77 | 5 | 83 | 0 | 0 | 0 | 98 | 789 | 31 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.467545 | 24.467545 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 431 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.201239 | 23.201239 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 431 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 81.661871 | 81.661871 | 0 | 86/5 | 0 | 77 | 4 | 151 | 0 | 0 | 0 | 182 | 1288 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 144.456061 | 144.456061 | 0 | 70/5 | 0 | 64 | 1 | 150 | 0 | 0 | 0 | 325 | 1855 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 76.067107 | 76.067107 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 487 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.193662 | 5.193662 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 486 | 0 | completed |
| legacy-goranov | 6.144002 | 6.144002 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 733 | 0 | completed |
| legacy-bulaev | 0.207221 | 0.207221 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 136 | completed |
## d4-simplex-vertices-first-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 51.771093 | 51.771093 | 0 | 87/5 | 0 | 78 | 4 | 82 | 0 | 0 | 0 | 96 | 786 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.066557 | 1.066557 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 56.737489 | 56.737489 | 0 | 89/5 | 0 | 79 | 5 | 85 | 0 | 0 | 0 | 96 | 715 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 3.59435 | 3.59435 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 6 | 5 | 0 | 0 | 0 | 0 | complete |
| a43-order | 72.748912 | 72.748912 | 0 | 87/5 | 0 | 78 | 4 | 83 | 0 | 0 | 0 | 99 | 778 | 80 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.86042 | 52.86042 | 0 | 87/5 | 0 | 78 | 4 | 83 | 0 | 0 | 0 | 97 | 786 | 17 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 23.547725 | 23.547725 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 448 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.2671 | 23.2671 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 448 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 25.865363 | 25.865363 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 449 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 167.137884 | 167.137884 | 0 | 70/5 | 0 | 64 | 1 | 150 | 0 | 0 | 0 | 325 | 1855 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 74.968072 | 74.968072 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 475 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.9335 | 4.9335 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 4.487979 | 4.487979 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 123 | 618 | 0 | completed |
| legacy-bulaev | 0.121664 | 0.121664 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
## d4-simplex-vertices-last-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 47.817965 | 47.817965 | 0 | 94/5 | 0 | 81 | 8 | 90 | 0 | 0 | 0 | 96 | 766 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.199048 | 1.199048 | 0 | 94/5 | 0 | 81 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 56.250551 | 56.250551 | 0 | 87/5 | 0 | 77 | 5 | 83 | 0 | 0 | 0 | 96 | 709 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 53.627076 | 53.627076 | 0 | 88/5 | 0 | 77 | 6 | 84 | 0 | 0 | 0 | 94 | 755 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 52.96176 | 52.96176 | 0 | 87/5 | 0 | 78 | 4 | 84 | 0 | 0 | 0 | 97 | 768 | 80 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 56.755509 | 56.755509 | 0 | 87/5 | 0 | 78 | 4 | 87 | 0 | 0 | 0 | 100 | 768 | 125 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.350068 | 25.350068 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.981992 | 28.981992 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 389 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 90.899525 | 90.899525 | 0 | 86/5 | 0 | 77 | 4 | 128 | 0 | 0 | 0 | 186 | 1301 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 128.517553 | 128.517553 | 0 | 70/5 | 0 | 64 | 1 | 150 | 0 | 0 | 0 | 325 | 1855 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 100.012931 | 100.012931 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 485 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.879646 | 7.879646 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 11.365531 | 11.365531 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 163 | 920 | 0 | completed |
| legacy-bulaev | 0.310448 | 0.310448 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 201 | completed |
## d4-cube-shuffled-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 58.767099 | 58.767099 | 0 | 86/16 | 0 | 67 | 3 | 70 | 0 | 0 | 0 | 96 | 731 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.225935 | 2.225935 | 0 | 95/16 | 0 | 74 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | complete |
| ordered | 98.022433 | 98.022433 | 0 | 83/16 | 0 | 63 | 4 | 67 | 0 | 0 | 0 | 96 | 667 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 45.089797 | 45.089797 | 0 | 82/16 | 0 | 63 | 3 | 67 | 0 | 0 | 0 | 95 | 691 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 43.629401 | 43.629401 | 0 | 80/16 | 0 | 63 | 1 | 68 | 0 | 0 | 0 | 99 | 696 | 50 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 41.712447 | 41.712447 | 0 | 82/16 | 0 | 63 | 3 | 67 | 0 | 0 | 0 | 97 | 757 | 28 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 31.680758 | 31.680758 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 587 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 34.592612 | 34.592612 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 587 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 73.358004 | 73.358004 | 0 | 69/16 | 0 | 51 | 2 | 85 | 0 | 0 | 0 | 176 | 1131 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 110.535329 | 110.535329 | 0 | 53/16 | 0 | 37 | 0 | 96 | 0 | 0 | 0 | 315 | 1738 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 107.654556 | 107.654556 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 666 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.709653 | 6.709653 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 670 | 0 | completed |
| legacy-goranov | 6.739685 | 6.739685 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 981 | 0 | completed |
| legacy-bulaev | 6.871476 | 6.871476 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 138 | 1027 | completed |
## d4-cube-vertices-first-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 42.816718 | 42.816718 | 0 | 79/16 | 0 | 60 | 3 | 64 | 0 | 0 | 0 | 96 | 666 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.654141 | 0.654141 | 0 | 89/16 | 0 | 67 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 39.463045 | 39.463045 | 0 | 84/16 | 0 | 63 | 5 | 69 | 0 | 0 | 0 | 96 | 687 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 37.020041 | 37.020041 | 0 | 76/16 | 0 | 56 | 4 | 61 | 0 | 0 | 0 | 89 | 634 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 30.568664 | 30.568664 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 63 | 91 | 438 | 0 | 0 | 0 | 0 | complete |
| a43-tie | 26.399794 | 26.399794 | 0 | 16/16 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 62 | 103 | 411 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 30.309201 | 30.309201 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 579 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 30.727974 | 30.727974 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 579 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 29.220643 | 29.220643 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 111 | 582 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 126.892888 | 126.892888 | 0 | 53/16 | 0 | 37 | 0 | 96 | 0 | 0 | 0 | 315 | 1738 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 73.078427 | 73.078427 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 481 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.168794 | 7.168794 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 618 | 0 | completed |
| legacy-goranov | 4.433642 | 4.433642 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 117 | 856 | 0 | completed |
| legacy-bulaev | 2.379308 | 2.379308 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 172 | 1068 | completed |
## d4-cube-vertices-last-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 60.634535 | 60.634535 | 0 | 90/16 | 0 | 71 | 3 | 74 | 0 | 0 | 0 | 96 | 703 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.45006 | 1.45006 | 0 | 95/16 | 0 | 74 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 70.463122 | 70.463122 | 0 | 81/16 | 0 | 60 | 5 | 66 | 0 | 0 | 0 | 96 | 687 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 84.303017 | 84.303017 | 0 | 83/16 | 0 | 64 | 3 | 67 | 0 | 0 | 0 | 95 | 752 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 63.539404 | 63.539404 | 0 | 83/16 | 0 | 65 | 2 | 73 | 0 | 0 | 0 | 101 | 713 | 110 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.023922 | 52.023922 | 0 | 90/16 | 0 | 71 | 3 | 75 | 0 | 0 | 0 | 97 | 703 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 36.424288 | 36.424288 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 546 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 47.556338 | 47.556338 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 546 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 87.271163 | 87.271163 | 0 | 73/16 | 0 | 55 | 2 | 79 | 0 | 0 | 0 | 188 | 1262 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 123.405886 | 123.405886 | 0 | 53/16 | 0 | 37 | 0 | 96 | 0 | 0 | 0 | 315 | 1738 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 135.374014 | 135.374014 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 845 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.239405 | 7.239405 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 613 | 0 | completed |
| legacy-goranov | 16.893247 | 16.893247 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 173 | 1210 | 0 | completed |
| legacy-bulaev | 2.300317 | 2.300317 | 0 | 18/16 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 137 | 1073 | completed |
## d4-crosspolytope-shuffled-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 58.024817 | 58.024817 | 0 | 92/8 | 0 | 82 | 2 | 85 | 0 | 0 | 0 | 96 | 573 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.543997 | 1.543997 | 0 | 96/8 | 0 | 85 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 60.967471 | 60.967471 | 0 | 88/8 | 0 | 78 | 2 | 80 | 0 | 0 | 0 | 96 | 613 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 52.839328 | 52.839328 | 0 | 92/8 | 0 | 82 | 2 | 85 | 0 | 0 | 0 | 96 | 573 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 57.146694 | 57.146694 | 0 | 88/8 | 0 | 78 | 2 | 85 | 0 | 0 | 0 | 101 | 610 | 67 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 51.528113 | 51.528113 | 0 | 92/8 | 0 | 82 | 2 | 88 | 0 | 0 | 0 | 99 | 573 | 37 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 33.999723 | 33.999723 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 312 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.538284 | 29.538284 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 312 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 27.021038 | 27.021038 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 251.605099 | 251.605099 | 0 | 86/8 | 0 | 76 | 2 | 202 | 0 | 0 | 0 | 363 | 2035 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 83.083295 | 83.083295 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 485 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.773213 | 4.773213 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 484 | 0 | completed |
| legacy-goranov | 28.328831 | 28.328831 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 184 | 976 | 0 | completed |
| legacy-bulaev | 1.541065 | 1.541065 | 0 | 10/8 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 230 | completed |
## d4-crosspolytope-vertices-first-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 41.57828 | 41.57828 | 0 | 92/8 | 0 | 82 | 2 | 85 | 0 | 0 | 0 | 96 | 593 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.685429 | 0.685429 | 0 | 57/8 | 0 | 49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 47.189807 | 47.189807 | 0 | 91/8 | 0 | 81 | 2 | 83 | 0 | 0 | 0 | 96 | 605 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 24.012943 | 24.012943 | 0 | 55/8 | 0 | 47 | 0 | 47 | 0 | 0 | 0 | 57 | 334 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 49.280947 | 49.280947 | 0 | 91/8 | 0 | 81 | 2 | 84 | 0 | 0 | 0 | 97 | 596 | 29 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 47.478883 | 47.478883 | 0 | 92/8 | 0 | 82 | 2 | 86 | 0 | 0 | 0 | 97 | 593 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 26.177976 | 26.177976 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 313 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.423408 | 22.423408 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 313 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 26.887361 | 26.887361 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 314 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 182.262452 | 182.262452 | 0 | 86/8 | 0 | 76 | 2 | 202 | 0 | 0 | 0 | 363 | 2035 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 95.378843 | 95.378843 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 472 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.254986 | 4.254986 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | completed |
| legacy-goranov | 9.580369 | 9.580369 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 0.404106 | 0.404106 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 227 | completed |
## d4-crosspolytope-vertices-last-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 43.948019 | 43.948019 | 0 | 90/8 | 0 | 80 | 2 | 82 | 0 | 0 | 0 | 96 | 601 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.725029 | 0.725029 | 0 | 95/8 | 0 | 85 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 47.739324 | 47.739324 | 0 | 90/8 | 0 | 80 | 2 | 82 | 0 | 0 | 0 | 96 | 592 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 44.752321 | 44.752321 | 0 | 88/8 | 0 | 79 | 1 | 80 | 0 | 0 | 0 | 95 | 598 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 40.426166 | 40.426166 | 0 | 90/8 | 0 | 80 | 2 | 85 | 0 | 0 | 0 | 99 | 601 | 38 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 44.061652 | 44.061652 | 0 | 90/8 | 0 | 80 | 2 | 84 | 0 | 0 | 0 | 98 | 601 | 21 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 23.207105 | 23.207105 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 436 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.127404 | 29.127404 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 436 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 29.864586 | 29.864586 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 438 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 132.29894 | 132.29894 | 0 | 86/8 | 0 | 76 | 2 | 202 | 0 | 0 | 0 | 363 | 2035 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 79.879852 | 79.879852 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.569346 | 3.569346 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 474 | 0 | completed |
| legacy-goranov | 8.420293 | 8.420293 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 0.515923 | 0.515923 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 227 | completed |
## d4-sphere-shuffled-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 43.736747 | 43.736747 | 0 | 89/32 | 0 | 47 | 10 | 58 | 0 | 0 | 0 | 96 | 688 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.289422 | 2.289422 | 0 | 96/32 | 0 | 48 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | complete |
| ordered | 60.369833 | 60.369833 | 0 | 91/32 | 0 | 47 | 12 | 60 | 0 | 0 | 0 | 96 | 653 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 60.453155 | 60.453155 | 0 | 89/32 | 0 | 47 | 10 | 58 | 0 | 0 | 0 | 96 | 688 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 99.204021 | 99.204021 | 0 | 89/32 | 0 | 48 | 9 | 117 | 0 | 0 | 0 | 187 | 644 | 1179 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 99.871431 | 99.871431 | 0 | 89/32 | 0 | 48 | 9 | 117 | 0 | 0 | 0 | 187 | 644 | 1179 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 83.008286 | 83.008286 | 0 | 85/32 | 0 | 45 | 8 | 109 | 0 | 0 | 0 | 179 | 1084 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 84.47378 | 84.47378 | 0 | 85/32 | 0 | 45 | 8 | 109 | 0 | 0 | 0 | 179 | 1084 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 91.340647 | 91.340647 | 0 | 86/32 | 0 | 45 | 9 | 110 | 0 | 0 | 0 | 182 | 1138 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 166.475363 | 166.475363 | 0 | 81/32 | 0 | 48 | 1 | 123 | 0 | 0 | 0 | 341 | 1988 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 110.375042 | 110.375042 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.132897 | 6.132897 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 9.208949 | 9.208949 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 865 | 0 | completed |
| legacy-bulaev | 1.033243 | 1.033243 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-sphere-vertices-first-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 46.947385 | 46.947385 | 0 | 85/32 | 0 | 46 | 7 | 53 | 0 | 0 | 0 | 96 | 664 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.911927 | 0.911927 | 0 | 95/32 | 0 | 48 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 43.028549 | 43.028549 | 0 | 91/32 | 0 | 47 | 12 | 60 | 0 | 0 | 0 | 96 | 642 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 41.572064 | 41.572064 | 0 | 90/32 | 0 | 48 | 10 | 58 | 0 | 0 | 0 | 95 | 661 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 48.888993 | 48.888993 | 0 | 85/32 | 0 | 46 | 7 | 54 | 0 | 0 | 0 | 106 | 656 | 133 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 53.382419 | 53.382419 | 0 | 85/32 | 0 | 46 | 7 | 54 | 0 | 0 | 0 | 106 | 656 | 133 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 79.371681 | 79.371681 | 0 | 88/32 | 0 | 46 | 10 | 112 | 0 | 0 | 0 | 179 | 1095 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 80.578481 | 80.578481 | 0 | 88/32 | 0 | 46 | 10 | 112 | 0 | 0 | 0 | 179 | 1095 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 80.27837 | 80.27837 | 0 | 86/32 | 0 | 47 | 7 | 109 | 0 | 0 | 0 | 181 | 1102 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 115.039651 | 115.039651 | 0 | 81/32 | 0 | 48 | 1 | 123 | 0 | 0 | 0 | 341 | 1988 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 74.77873 | 74.77873 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.176968 | 6.176968 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 7.077092 | 7.077092 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 0.775945 | 0.775945 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-sphere-vertices-last-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 43.844863 | 43.844863 | 0 | 91/32 | 0 | 48 | 11 | 60 | 0 | 0 | 0 | 96 | 661 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.997903 | 0.997903 | 0 | 95/32 | 0 | 48 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 45.110959 | 45.110959 | 0 | 91/32 | 0 | 47 | 12 | 60 | 0 | 0 | 0 | 96 | 642 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 42.45808 | 42.45808 | 0 | 91/32 | 0 | 48 | 11 | 60 | 0 | 0 | 0 | 95 | 689 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 98.800194 | 98.800194 | 0 | 81/32 | 0 | 46 | 3 | 100 | 0 | 0 | 0 | 176 | 575 | 1478 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 106.72433 | 106.72433 | 0 | 81/32 | 0 | 46 | 3 | 100 | 0 | 0 | 0 | 175 | 581 | 1463 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 119.458624 | 119.458624 | 0 | 88/32 | 0 | 46 | 10 | 112 | 0 | 0 | 0 | 179 | 1094 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 133.687818 | 133.687818 | 0 | 88/32 | 0 | 46 | 10 | 112 | 0 | 0 | 0 | 179 | 1094 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 80.23011 | 80.23011 | 0 | 83/32 | 0 | 45 | 6 | 107 | 0 | 0 | 0 | 181 | 1128 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 184.709646 | 184.709646 | 0 | 81/32 | 0 | 48 | 1 | 123 | 0 | 0 | 0 | 341 | 1988 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 104.949504 | 104.949504 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.987071 | 3.987071 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 6.223762 | 6.223762 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 1.097916 | 1.097916 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
## d4-affine-slice-shuffled-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.412357 | 30.412357 | 0 | 60/4 | 0 | 20 | 36 | 57 | 0 | 0 | 0 | 96 | 320 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.451319 | 0.451319 | 0 | 85/4 | 0 | 21 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | complete |
| ordered | 30.296489 | 30.296489 | 0 | 67/4 | 0 | 21 | 42 | 63 | 0 | 0 | 0 | 96 | 311 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 29.489674 | 29.489674 | 0 | 64/4 | 0 | 21 | 39 | 61 | 0 | 0 | 0 | 85 | 287 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 32.148001 | 32.148001 | 0 | 52/4 | 0 | 19 | 29 | 50 | 0 | 0 | 0 | 96 | 304 | 15 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 31.512788 | 31.512788 | 0 | 57/4 | 0 | 20 | 33 | 56 | 0 | 0 | 0 | 93 | 296 | 19 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.045627 | 25.045627 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 250 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 24.263466 | 24.263466 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 250 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 45.190439 | 45.190439 | 0 | 45/4 | 0 | 18 | 23 | 90 | 0 | 0 | 0 | 156 | 499 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 49.493686 | 49.493686 | 0 | 18/4 | 0 | 9 | 5 | 67 | 0 | 0 | 0 | 193 | 450 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 54.207742 | 54.207742 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 337 | 0 | 0 | 0 | completed |
| legacy-shorikov | 2.934692 | 2.934692 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 324 | 0 | completed |
| legacy-goranov | 3.496221 | 3.496221 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 336 | 0 | completed |
| legacy-bulaev | 0.228802 | 0.228802 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 197 | completed |
## d4-affine-slice-vertices-first-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 32.266104 | 32.266104 | 0 | 55/4 | 0 | 20 | 31 | 51 | 0 | 0 | 0 | 96 | 310 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.478487 | 0.478487 | 0 | 44/4 | 0 | 9 | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | complete |
| ordered | 33.223428 | 33.223428 | 0 | 52/4 | 0 | 17 | 31 | 48 | 0 | 0 | 0 | 96 | 315 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 16.653759 | 16.653759 | 0 | 31/4 | 0 | 9 | 18 | 27 | 0 | 0 | 0 | 44 | 132 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 30.768622 | 30.768622 | 0 | 55/4 | 0 | 20 | 31 | 52 | 0 | 0 | 0 | 97 | 310 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 35.665874 | 35.665874 | 0 | 55/4 | 0 | 20 | 31 | 52 | 0 | 0 | 0 | 97 | 310 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 28.534095 | 28.534095 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 255 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.173232 | 23.173232 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 255 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 28.154505 | 28.154505 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 259 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 52.4802 | 52.4802 | 0 | 18/4 | 0 | 9 | 5 | 67 | 0 | 0 | 0 | 193 | 450 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 46.628137 | 46.628137 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 285 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.421141 | 3.421141 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 328 | 0 | completed |
| legacy-goranov | 2.039107 | 2.039107 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 287 | 0 | completed |
| legacy-bulaev | 0.21651 | 0.21651 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 197 | completed |
## d4-affine-slice-vertices-last-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.454755 | 28.454755 | 0 | 53/4 | 0 | 20 | 29 | 49 | 0 | 0 | 0 | 96 | 319 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.690458 | 0.690458 | 0 | 85/4 | 0 | 21 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | complete |
| ordered | 33.437495 | 33.437495 | 0 | 71/4 | 0 | 21 | 46 | 67 | 0 | 0 | 0 | 96 | 313 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 27.39155 | 27.39155 | 0 | 51/4 | 0 | 21 | 26 | 47 | 0 | 0 | 0 | 85 | 272 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 32.518583 | 32.518583 | 0 | 53/4 | 0 | 20 | 29 | 50 | 0 | 0 | 0 | 97 | 319 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 33.363602 | 33.363602 | 0 | 53/4 | 0 | 20 | 29 | 50 | 0 | 0 | 0 | 97 | 319 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.984445 | 24.984445 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 271 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 22.310404 | 22.310404 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 271 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 47.020509 | 47.020509 | 0 | 37/4 | 0 | 19 | 14 | 72 | 0 | 0 | 0 | 149 | 473 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 50.259922 | 50.259922 | 0 | 18/4 | 0 | 9 | 5 | 67 | 0 | 0 | 0 | 193 | 450 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 55.868934 | 55.868934 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 342 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.874835 | 3.874835 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 318 | 0 | completed |
| legacy-goranov | 2.597565 | 2.597565 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 363 | 0 | completed |
| legacy-bulaev | 0.255272 | 0.255272 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 13 | 196 | completed |
## d4-ill-conditioned-simplex-shuffled-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 47.581481 | 47.581481 | 0 | 90/5 | 0 | 80 | 5 | 85 | 0 | 0 | 0 | 96 | 680 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.133604 | 2.133604 | 0 | 96/5 | 0 | 84 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 43.089242 | 43.089242 | 0 | 89/5 | 0 | 81 | 3 | 84 | 0 | 0 | 0 | 96 | 609 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 53.115692 | 53.115692 | 0 | 90/5 | 0 | 80 | 5 | 85 | 0 | 0 | 0 | 96 | 680 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 47.832074 | 47.832074 | 0 | 90/5 | 0 | 80 | 5 | 86 | 0 | 0 | 0 | 96 | 680 | 41 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 48.197976 | 48.197976 | 0 | 90/5 | 0 | 80 | 5 | 86 | 0 | 0 | 0 | 96 | 680 | 43 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 28.976894 | 28.976894 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 27.25941 | 27.25941 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 88.99193 | 88.99193 | 0 | 89/5 | 0 | 81 | 3 | 120 | 0 | 0 | 0 | 187 | 1354 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 146.492164 | 146.492164 | 0 | 80/5 | 0 | 74 | 1 | 170 | 0 | 0 | 0 | 353 | 2051 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 61.965793 | 61.965793 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 389 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.544688 | 5.544688 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 386 | 0 | completed |
| legacy-goranov | 6.356392 | 6.356392 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 717 | 0 | completed |
| legacy-bulaev | 0.298574 | 0.298574 | 0 | 6/5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 142 | completed |
## d4-ill-conditioned-simplex-vertices-first-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 39.082475 | 39.082475 | 0 | 91/5 | 0 | 83 | 3 | 86 | 0 | 0 | 0 | 96 | 676 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 3.067741 | 3.067741 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 41.075068 | 41.075068 | 0 | 92/5 | 0 | 84 | 3 | 87 | 0 | 0 | 0 | 96 | 666 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 5.254285 | 5.254285 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 4 | 5 | 0 | 0 | 0 | 0 | complete |
| a43-order | 39.603218 | 39.603218 | 0 | 91/5 | 0 | 83 | 3 | 87 | 0 | 0 | 0 | 97 | 676 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 42.522404 | 42.522404 | 0 | 91/5 | 0 | 83 | 3 | 87 | 0 | 0 | 0 | 97 | 676 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.673508 | 24.673508 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 50.324037 | 50.324037 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 143.139748 | 143.139748 | 0 | 87/5 | 0 | 79 | 3 | 115 | 0 | 0 | 0 | 183 | 1393 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 185.13722 | 185.13722 | 0 | 80/5 | 0 | 74 | 1 | 170 | 0 | 0 | 0 | 353 | 2051 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 65.971234 | 65.971234 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.130597 | 4.130597 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 385 | 0 | completed |
| legacy-goranov | 6.763571 | 6.763571 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 177 | 727 | 0 | completed |
| legacy-bulaev | 0.089956 | 0.089956 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
## d4-ill-conditioned-simplex-vertices-last-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 98.429961 | 98.429961 | 0 | 92/5 | 0 | 83 | 4 | 87 | 0 | 0 | 0 | 96 | 666 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.022697 | 1.022697 | 0 | 96/5 | 0 | 84 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | complete |
| ordered | 100.114202 | 100.114202 | 0 | 92/5 | 0 | 84 | 3 | 87 | 0 | 0 | 0 | 96 | 666 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 43.983918 | 43.983918 | 0 | 92/5 | 0 | 83 | 4 | 87 | 0 | 0 | 0 | 96 | 666 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 42.492861 | 42.492861 | 0 | 89/5 | 0 | 80 | 4 | 86 | 0 | 0 | 0 | 96 | 667 | 26 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 51.221367 | 51.221367 | 0 | 92/5 | 0 | 83 | 4 | 92 | 0 | 0 | 0 | 101 | 666 | 89 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.777084 | 24.777084 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 27.40901 | 27.40901 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 80.218655 | 80.218655 | 0 | 88/5 | 0 | 81 | 2 | 116 | 0 | 0 | 0 | 186 | 1286 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 232.328214 | 232.328214 | 0 | 80/5 | 0 | 74 | 1 | 170 | 0 | 0 | 0 | 353 | 2051 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 79.642598 | 79.642598 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 387 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.445864 | 4.445864 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 397 | 0 | completed |
| legacy-goranov | 13.636095 | 13.636095 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 733 | 0 | completed |
| legacy-bulaev | 0.301787 | 0.301787 | 0 | 6/5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 16 | 186 | completed |
## d5-simplex-shuffled-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 67.116502 | 67.116502 | 0 | 93/6 | 0 | 85 | 2 | 87 | 0 | 0 | 0 | 96 | 947 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.672018 | 1.672018 | 0 | 95/6 | 0 | 86 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 0 | 0 | 0 | complete |
| ordered | 78.904019 | 78.904019 | 0 | 91/6 | 0 | 81 | 4 | 86 | 0 | 0 | 0 | 96 | 965 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 65.683693 | 65.683693 | 0 | 94/6 | 0 | 85 | 3 | 89 | 0 | 0 | 0 | 95 | 934 | 23 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 62.31186 | 62.31186 | 0 | 93/6 | 0 | 85 | 2 | 92 | 0 | 0 | 0 | 101 | 947 | 68 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 60.21646 | 60.21646 | 0 | 93/6 | 0 | 85 | 2 | 91 | 0 | 0 | 0 | 100 | 947 | 62 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 30.918502 | 30.918502 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 33.023052 | 33.023052 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 87.824801 | 87.824801 | 0 | 90/6 | 0 | 82 | 2 | 138 | 0 | 0 | 0 | 187 | 1704 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 133.533467 | 133.533467 | 0 | 80/6 | 0 | 74 | 0 | 127 | 0 | 0 | 0 | 346 | 2395 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 108.632413 | 108.632413 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 595 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.80163 | 8.80163 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 578 | 0 | completed |
| legacy-goranov | 13.762021 | 13.762021 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1046 | 0 | completed |
| legacy-bulaev | 0.351375 | 0.351375 | 0 | 7/6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 19 | 171 | completed |
## d5-simplex-vertices-first-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 50.211032 | 50.211032 | 0 | 94/6 | 0 | 85 | 3 | 89 | 0 | 0 | 0 | 96 | 901 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.249264 | 1.249264 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 43.770062 | 43.770062 | 0 | 93/6 | 0 | 83 | 4 | 88 | 0 | 0 | 0 | 96 | 934 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 4.829925 | 4.829925 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 5 | 6 | 0 | 0 | 0 | 0 | complete |
| a43-order | 47.798689 | 47.798689 | 0 | 94/6 | 0 | 85 | 3 | 90 | 0 | 0 | 0 | 97 | 901 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 51.135741 | 51.135741 | 0 | 94/6 | 0 | 85 | 3 | 90 | 0 | 0 | 0 | 97 | 901 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.509518 | 25.509518 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 46.844298 | 46.844298 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 32.456284 | 32.456284 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 485 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 136.778257 | 136.778257 | 0 | 80/6 | 0 | 74 | 0 | 127 | 0 | 0 | 0 | 346 | 2395 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 81.363296 | 81.363296 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 570 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.20239 | 6.20239 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 5.161325 | 5.161325 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 712 | 0 | completed |
| legacy-bulaev | 0.22957 | 0.22957 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
## d5-simplex-vertices-last-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 52.060658 | 52.060658 | 0 | 91/6 | 0 | 84 | 1 | 86 | 0 | 0 | 0 | 96 | 931 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.495107 | 2.495107 | 0 | 94/6 | 0 | 86 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 0 | 0 | complete |
| ordered | 45.887253 | 45.887253 | 0 | 95/6 | 0 | 85 | 4 | 90 | 0 | 0 | 0 | 96 | 947 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 55.52601 | 55.52601 | 0 | 90/6 | 0 | 84 | 0 | 84 | 0 | 0 | 0 | 94 | 959 | 14 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 46.457862 | 46.457862 | 0 | 91/6 | 0 | 84 | 1 | 87 | 0 | 0 | 0 | 97 | 931 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 46.098176 | 46.098176 | 0 | 91/6 | 0 | 84 | 1 | 87 | 0 | 0 | 0 | 97 | 931 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.719672 | 25.719672 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 430 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.280855 | 25.280855 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 430 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 97.07321 | 97.07321 | 0 | 91/6 | 0 | 84 | 1 | 135 | 0 | 0 | 0 | 187 | 1670 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 166.084248 | 166.084248 | 0 | 80/6 | 0 | 74 | 0 | 127 | 0 | 0 | 0 | 346 | 2395 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 112.497051 | 112.497051 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 580 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.721947 | 5.721947 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 587 | 0 | completed |
| legacy-goranov | 9.99104 | 9.99104 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 158 | 1058 | 0 | completed |
| legacy-bulaev | 0.214834 | 0.214834 | 0 | 7/6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 19 | 192 | completed |
## d5-cube-shuffled-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 72.934831 | 72.934831 | 0 | 81/32 | 0 | 48 | 1 | 50 | 0 | 0 | 0 | 96 | 839 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.387272 | 1.387272 | 0 | 96/32 | 0 | 61 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 0 | complete |
| ordered | 75.130315 | 75.130315 | 0 | 62/32 | 0 | 30 | 0 | 31 | 0 | 0 | 0 | 96 | 748 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 72.883916 | 72.883916 | 0 | 81/32 | 0 | 48 | 1 | 50 | 0 | 0 | 0 | 96 | 839 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 79.968761 | 79.968761 | 0 | 81/32 | 0 | 48 | 1 | 52 | 0 | 0 | 0 | 98 | 839 | 14 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 50.695247 | 50.695247 | 0 | 81/32 | 0 | 48 | 1 | 52 | 0 | 0 | 0 | 98 | 839 | 27 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 47.405409 | 47.405409 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 894 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 41.69729 | 41.69729 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 894 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 68.511736 | 68.511736 | 0 | 73/32 | 0 | 40 | 1 | 67 | 0 | 0 | 0 | 176 | 1384 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 123.18295 | 123.18295 | 0 | 64/32 | 0 | 32 | 0 | 58 | 0 | 0 | 0 | 332 | 2162 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 146.976938 | 146.976938 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 840 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.504102 | 9.504102 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 740 | 0 | completed |
| legacy-goranov | 11.225219 | 11.225219 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 1113 | 0 | completed |
| legacy-bulaev | 5.540218 | 5.540218 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | 257 | 1580 | completed |
## d5-cube-vertices-first-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 42.924205 | 42.924205 | 0 | 78/32 | 0 | 46 | 0 | 46 | 0 | 0 | 0 | 96 | 835 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.779016 | 1.779016 | 0 | 95/32 | 0 | 60 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | complete |
| ordered | 48.331095 | 48.331095 | 0 | 85/32 | 0 | 52 | 1 | 53 | 0 | 0 | 0 | 96 | 866 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 37.94887 | 37.94887 | 0 | 81/32 | 0 | 48 | 1 | 50 | 0 | 0 | 0 | 95 | 794 | 20 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 43.679687 | 43.679687 | 0 | 77/32 | 0 | 45 | 0 | 46 | 0 | 0 | 0 | 95 | 765 | 17 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 38.036451 | 38.036451 | 0 | 77/32 | 0 | 45 | 0 | 46 | 0 | 0 | 0 | 95 | 765 | 44 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 40.773839 | 40.773839 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 855 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 39.068647 | 39.068647 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 855 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 37.000834 | 37.000834 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127 | 862 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 117.697907 | 117.697907 | 0 | 64/32 | 0 | 32 | 0 | 58 | 0 | 0 | 0 | 332 | 2162 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 88.69112 | 88.69112 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 593 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.384955 | 7.384955 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 702 | 0 | completed |
| legacy-goranov | 7.920504 | 7.920504 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127 | 1007 | 0 | completed |
| legacy-bulaev | 4.594697 | 4.594697 | 0 | 33/32 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53 | 396 | 1897 | completed |
## d5-cube-vertices-last-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 45.278231 | 45.278231 | 0 | 78/32 | 0 | 46 | 0 | 46 | 0 | 0 | 0 | 96 | 783 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.000208 | 1.000208 | 0 | 95/32 | 0 | 61 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 49.174926 | 49.174926 | 0 | 86/32 | 0 | 51 | 3 | 55 | 0 | 0 | 0 | 96 | 874 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 48.994595 | 48.994595 | 0 | 81/32 | 0 | 49 | 0 | 49 | 0 | 0 | 0 | 95 | 783 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 48.566881 | 48.566881 | 0 | 81/32 | 0 | 49 | 0 | 50 | 0 | 0 | 0 | 97 | 779 | 45 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 45.213627 | 45.213627 | 0 | 77/32 | 0 | 45 | 0 | 47 | 0 | 0 | 0 | 98 | 788 | 115 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 50.83563 | 50.83563 | 0 | 34/32 | 0 | 2 | 0 | 15 | 0 | 0 | 0 | 136 | 908 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 50.73813 | 50.73813 | 0 | 34/32 | 0 | 2 | 0 | 15 | 0 | 0 | 0 | 136 | 908 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 75.476732 | 75.476732 | 0 | 82/32 | 0 | 50 | 0 | 59 | 0 | 0 | 0 | 189 | 1598 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 119.855677 | 119.855677 | 0 | 64/32 | 0 | 32 | 0 | 58 | 0 | 0 | 0 | 332 | 2162 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 179.269442 | 179.269442 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1078 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.437061 | 5.437061 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 704 | 0 | completed |
| legacy-goranov | 15.668358 | 15.668358 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1410 | 0 | completed |
| legacy-bulaev | 3.765533 | 3.765533 | 0 | 34/32 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | 283 | 2091 | completed |
## d5-crosspolytope-shuffled-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 41.882303 | 41.882303 | 0 | 91/10 | 0 | 75 | 6 | 81 | 0 | 0 | 0 | 96 | 641 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.124874 | 2.124874 | 0 | 95/10 | 0 | 79 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | complete |
| ordered | 43.21405 | 43.21405 | 0 | 89/10 | 0 | 73 | 6 | 79 | 0 | 0 | 0 | 96 | 628 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 47.684358 | 47.684358 | 0 | 91/10 | 0 | 76 | 5 | 81 | 0 | 0 | 0 | 95 | 625 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 41.530298 | 41.530298 | 0 | 91/10 | 0 | 75 | 6 | 85 | 0 | 0 | 0 | 100 | 641 | 30 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 42.24583 | 42.24583 | 0 | 91/10 | 0 | 75 | 6 | 82 | 0 | 0 | 0 | 97 | 641 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 27.398325 | 27.398325 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 318 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 23.336383 | 23.336383 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 318 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 28.96984 | 28.96984 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 320 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 124.541168 | 124.541168 | 0 | 79/10 | 0 | 68 | 1 | 163 | 0 | 0 | 0 | 351 | 1925 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 87.998358 | 87.998358 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 591 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.012557 | 7.012557 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 577 | 0 | completed |
| legacy-goranov | 14.596632 | 14.596632 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1176 | 0 | completed |
| legacy-bulaev | 0.450271 | 0.450271 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 312 | completed |
## d5-crosspolytope-vertices-first-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 45.614031 | 45.614031 | 0 | 89/10 | 0 | 73 | 6 | 79 | 0 | 0 | 0 | 96 | 637 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.638426 | 0.638426 | 0 | 59/10 | 0 | 47 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 36.369253 | 36.369253 | 0 | 90/10 | 0 | 74 | 6 | 80 | 0 | 0 | 0 | 96 | 648 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 26.156394 | 26.156394 | 0 | 57/10 | 0 | 45 | 2 | 47 | 0 | 0 | 0 | 59 | 369 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 39.356675 | 39.356675 | 0 | 89/10 | 0 | 73 | 6 | 80 | 0 | 0 | 0 | 98 | 633 | 30 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 58.492061 | 58.492061 | 0 | 89/10 | 0 | 73 | 6 | 80 | 0 | 0 | 0 | 98 | 633 | 38 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 40.019336 | 40.019336 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 566 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.967954 | 28.967954 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 566 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 26.12315 | 26.12315 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 569 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 125.962942 | 125.962942 | 0 | 79/10 | 0 | 68 | 1 | 163 | 0 | 0 | 0 | 351 | 1925 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 81.727383 | 81.727383 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 564 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.617671 | 6.617671 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 12.172835 | 12.172835 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 0.484005 | 0.484005 | 0 | 11/10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 293 | completed |
## d5-crosspolytope-vertices-last-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 45.473858 | 45.473858 | 0 | 92/10 | 0 | 76 | 6 | 82 | 0 | 0 | 0 | 96 | 651 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.796409 | 0.796409 | 0 | 95/10 | 0 | 79 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 38.491473 | 38.491473 | 0 | 91/10 | 0 | 76 | 5 | 81 | 0 | 0 | 0 | 96 | 643 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 39.743949 | 39.743949 | 0 | 88/10 | 0 | 73 | 5 | 78 | 0 | 0 | 0 | 95 | 662 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 37.673692 | 37.673692 | 0 | 92/10 | 0 | 76 | 6 | 83 | 0 | 0 | 0 | 97 | 651 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 44.147139 | 44.147139 | 0 | 92/10 | 0 | 76 | 6 | 83 | 0 | 0 | 0 | 97 | 651 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.142011 | 24.142011 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 379 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.030888 | 26.030888 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 379 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 25.955179 | 25.955179 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 106 | 382 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 158.430261 | 158.430261 | 0 | 79/10 | 0 | 68 | 1 | 163 | 0 | 0 | 0 | 351 | 1925 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 102.138782 | 102.138782 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 585 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.539098 | 6.539098 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 569 | 0 | completed |
| legacy-goranov | 9.316995 | 9.316995 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 0.766446 | 0.766446 | 0 | 11/10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 293 | completed |
## d5-sphere-shuffled-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 47.135888 | 47.135888 | 0 | 91/32 | 0 | 47 | 12 | 60 | 0 | 0 | 0 | 96 | 724 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.708754 | 1.708754 | 0 | 95/32 | 0 | 47 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 56.221637 | 56.221637 | 0 | 92/32 | 0 | 45 | 15 | 60 | 0 | 0 | 0 | 96 | 740 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 51.35281 | 51.35281 | 0 | 88/32 | 0 | 47 | 9 | 56 | 0 | 0 | 0 | 95 | 747 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 48.47057 | 48.47057 | 0 | 91/32 | 0 | 47 | 12 | 62 | 0 | 0 | 0 | 100 | 724 | 68 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 49.428173 | 49.428173 | 0 | 91/32 | 0 | 47 | 12 | 62 | 0 | 0 | 0 | 100 | 724 | 68 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 79.63757 | 79.63757 | 0 | 83/32 | 0 | 39 | 12 | 104 | 0 | 0 | 0 | 175 | 1248 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 78.78885 | 78.78885 | 0 | 83/32 | 0 | 39 | 12 | 104 | 0 | 0 | 0 | 175 | 1248 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 88.230792 | 88.230792 | 0 | 90/32 | 0 | 44 | 14 | 119 | 0 | 0 | 0 | 186 | 1296 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 136.021938 | 136.021938 | 0 | 79/32 | 0 | 44 | 3 | 116 | 0 | 0 | 0 | 340 | 2075 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 102.914517 | 102.914517 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 621 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.783474 | 7.783474 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 10.555783 | 10.555783 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 1.075008 | 1.075008 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-sphere-vertices-first-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 50.038034 | 50.038034 | 0 | 94/32 | 0 | 46 | 16 | 62 | 0 | 0 | 0 | 96 | 731 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.188711 | 1.188711 | 0 | 94/32 | 0 | 46 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 44.746174 | 44.746174 | 0 | 90/32 | 0 | 46 | 12 | 58 | 0 | 0 | 0 | 96 | 739 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 46.732202 | 46.732202 | 0 | 92/32 | 0 | 46 | 14 | 61 | 0 | 0 | 0 | 94 | 702 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 54.042426 | 54.042426 | 0 | 94/32 | 0 | 46 | 16 | 63 | 0 | 0 | 0 | 113 | 726 | 249 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.380885 | 52.380885 | 0 | 94/32 | 0 | 46 | 16 | 63 | 0 | 0 | 0 | 113 | 726 | 252 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 79.229483 | 79.229483 | 0 | 89/32 | 0 | 45 | 12 | 115 | 0 | 0 | 0 | 180 | 1341 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 87.616043 | 87.616043 | 0 | 89/32 | 0 | 45 | 12 | 115 | 0 | 0 | 0 | 180 | 1341 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 88.728765 | 88.728765 | 0 | 82/32 | 0 | 42 | 8 | 106 | 0 | 0 | 0 | 181 | 1271 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 128.264096 | 128.264096 | 0 | 79/32 | 0 | 44 | 3 | 116 | 0 | 0 | 0 | 340 | 2075 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 90.75607 | 90.75607 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 620 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.486298 | 6.486298 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 12.246588 | 12.246588 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.823367 | 0.823367 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-sphere-vertices-last-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 48.573238 | 48.573238 | 0 | 90/32 | 0 | 46 | 12 | 58 | 0 | 0 | 0 | 96 | 689 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.993502 | 0.993502 | 0 | 93/32 | 0 | 47 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 0 | complete |
| ordered | 52.455197 | 52.455197 | 0 | 90/32 | 0 | 46 | 12 | 58 | 0 | 0 | 0 | 96 | 739 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 48.602361 | 48.602361 | 0 | 87/32 | 0 | 46 | 9 | 56 | 0 | 0 | 0 | 93 | 717 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 50.708796 | 50.708796 | 0 | 89/32 | 0 | 46 | 11 | 64 | 0 | 0 | 0 | 100 | 734 | 117 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 55.525522 | 55.525522 | 0 | 88/32 | 0 | 46 | 10 | 62 | 0 | 0 | 0 | 96 | 705 | 109 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 114.52701 | 114.52701 | 0 | 89/32 | 0 | 45 | 12 | 115 | 0 | 0 | 0 | 180 | 1341 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 80.36232 | 80.36232 | 0 | 89/32 | 0 | 45 | 12 | 115 | 0 | 0 | 0 | 180 | 1341 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 88.03244 | 88.03244 | 0 | 77/32 | 0 | 42 | 3 | 96 | 0 | 0 | 0 | 177 | 1255 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 135.478567 | 135.478567 | 0 | 79/32 | 0 | 44 | 3 | 116 | 0 | 0 | 0 | 340 | 2075 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 110.276495 | 110.276495 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 621 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.058514 | 7.058514 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 644 | 0 | completed |
| legacy-goranov | 10.577224 | 10.577224 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.843482 | 0.843482 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
## d5-affine-slice-shuffled-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 37.737457 | 37.737457 | 0 | 86/8 | 0 | 62 | 16 | 78 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.766866 | 0.766866 | 0 | 94/8 | 0 | 65 | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 60.842943 | 60.842943 | 0 | 86/8 | 0 | 62 | 16 | 78 | 0 | 0 | 0 | 96 | 502 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 50.748537 | 50.748537 | 0 | 81/8 | 0 | 60 | 13 | 73 | 0 | 0 | 0 | 94 | 522 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 47.466591 | 47.466591 | 0 | 86/8 | 0 | 62 | 16 | 79 | 0 | 0 | 0 | 97 | 501 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 45.440963 | 45.440963 | 0 | 86/8 | 0 | 62 | 16 | 79 | 0 | 0 | 0 | 97 | 501 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 29.80962 | 29.80962 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 382 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 39.295423 | 39.295423 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 382 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 114.810568 | 114.810568 | 0 | 77/8 | 0 | 59 | 10 | 117 | 0 | 0 | 0 | 176 | 934 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 114.462127 | 114.462127 | 0 | 54/8 | 0 | 41 | 5 | 172 | 0 | 0 | 0 | 294 | 1252 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 87.322986 | 87.322986 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 535 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.552367 | 7.552367 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 440 | 0 | completed |
| legacy-goranov | 4.295493 | 4.295493 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 573 | 0 | completed |
| legacy-bulaev | 0.563905 | 0.563905 | 0 | 11/8 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 55 | 490 | completed |
## d5-affine-slice-vertices-first-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 63.432825 | 63.432825 | 0 | 86/8 | 0 | 61 | 17 | 78 | 0 | 0 | 0 | 96 | 479 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.693113 | 0.693113 | 0 | 73/8 | 0 | 45 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 39.62843 | 39.62843 | 0 | 86/8 | 0 | 64 | 14 | 79 | 0 | 0 | 0 | 96 | 504 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 30.462224 | 30.462224 | 0 | 62/8 | 0 | 41 | 13 | 54 | 0 | 0 | 0 | 73 | 325 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 35.293057 | 35.293057 | 0 | 79/8 | 0 | 58 | 13 | 72 | 0 | 0 | 0 | 94 | 493 | 18 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 39.675434 | 39.675434 | 0 | 79/8 | 0 | 58 | 13 | 72 | 0 | 0 | 0 | 94 | 493 | 20 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.918025 | 24.918025 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 372 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 30.732653 | 30.732653 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 372 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 30.015166 | 30.015166 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 399 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 89.744339 | 89.744339 | 0 | 54/8 | 0 | 41 | 5 | 172 | 0 | 0 | 0 | 294 | 1252 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 67.109378 | 67.109378 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 381 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.531418 | 5.531418 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 423 | 0 | completed |
| legacy-goranov | 3.303179 | 3.303179 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 407 | 0 | completed |
| legacy-bulaev | 1.169295 | 1.169295 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 79 | 600 | completed |
## d5-affine-slice-vertices-last-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 42.231303 | 42.231303 | 0 | 85/8 | 0 | 63 | 14 | 77 | 0 | 0 | 0 | 96 | 524 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.482818 | 0.482818 | 0 | 95/8 | 0 | 65 | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | complete |
| ordered | 41.48986 | 41.48986 | 0 | 84/8 | 0 | 62 | 14 | 76 | 0 | 0 | 0 | 96 | 499 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 39.66838 | 39.66838 | 0 | 85/8 | 0 | 63 | 14 | 77 | 0 | 0 | 0 | 95 | 533 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 39.477921 | 39.477921 | 0 | 85/8 | 0 | 63 | 14 | 78 | 0 | 0 | 0 | 97 | 524 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 37.403474 | 37.403474 | 0 | 85/8 | 0 | 63 | 14 | 79 | 0 | 0 | 0 | 98 | 524 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 26.868224 | 26.868224 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 375 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.517479 | 25.517479 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 375 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 64.657993 | 64.657993 | 0 | 78/8 | 0 | 60 | 10 | 116 | 0 | 0 | 0 | 178 | 943 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 99.142979 | 99.142979 | 0 | 54/8 | 0 | 41 | 5 | 172 | 0 | 0 | 0 | 294 | 1252 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 89.425439 | 89.425439 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 561 | 0 | 0 | 0 | completed |
| legacy-shorikov | 5.696803 | 5.696803 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 417 | 0 | completed |
| legacy-goranov | 5.235149 | 5.235149 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 128 | 626 | 0 | completed |
| legacy-bulaev | 0.689341 | 0.689341 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 65 | 591 | completed |
## d5-ill-conditioned-simplex-shuffled-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 54.415522 | 54.415522 | 0 | 93/6 | 0 | 85 | 2 | 88 | 0 | 0 | 0 | 96 | 947 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.454458 | 2.454458 | 0 | 96/6 | 0 | 87 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 0 | 0 | complete |
| ordered | 75.727465 | 75.727465 | 0 | 92/6 | 0 | 84 | 2 | 87 | 0 | 0 | 0 | 96 | 913 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 54.154383 | 54.154383 | 0 | 93/6 | 0 | 85 | 2 | 88 | 0 | 0 | 0 | 96 | 947 | 18 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 55.819138 | 55.819138 | 0 | 93/6 | 0 | 85 | 2 | 89 | 0 | 0 | 0 | 97 | 947 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.011839 | 52.011839 | 0 | 93/6 | 0 | 85 | 2 | 89 | 0 | 0 | 0 | 97 | 947 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 79.413866 | 79.413866 | 0 | 79/6 | 0 | 72 | 1 | 149 | 0 | 0 | 0 | 172 | 1601 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 89.09837 | 89.09837 | 0 | 79/6 | 0 | 72 | 1 | 149 | 0 | 0 | 0 | 172 | 1601 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 90.461616 | 90.461616 | 0 | 91/6 | 0 | 84 | 1 | 108 | 0 | 0 | 0 | 186 | 1720 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 149.499213 | 149.499213 | 0 | 85/6 | 0 | 79 | 0 | 146 | 0 | 0 | 0 | 358 | 2586 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 76.75526 | 76.75526 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 436 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.087291 | 6.087291 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 432 | 0 | completed |
| legacy-goranov | 8.343257 | 8.343257 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 789 | 0 | completed |
| legacy-bulaev | 0.253037 | 0.253037 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 18 | 185 | completed |
## d5-ill-conditioned-simplex-vertices-first-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 52.495845 | 52.495845 | 0 | 93/6 | 0 | 85 | 2 | 88 | 0 | 0 | 0 | 96 | 951 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.710499 | 2.710499 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | complete |
| ordered | 46.442078 | 46.442078 | 0 | 93/6 | 0 | 85 | 2 | 88 | 0 | 0 | 0 | 96 | 874 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 4.34138 | 4.34138 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 5 | 6 | 0 | 0 | 0 | 0 | complete |
| a43-order | 47.34332 | 47.34332 | 0 | 93/6 | 0 | 85 | 2 | 89 | 0 | 0 | 0 | 97 | 951 | 12 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.499895 | 52.499895 | 0 | 93/6 | 0 | 85 | 2 | 89 | 0 | 0 | 0 | 97 | 951 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 83.963724 | 83.963724 | 0 | 80/6 | 0 | 73 | 1 | 148 | 0 | 0 | 0 | 170 | 1606 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 75.487068 | 75.487068 | 0 | 80/6 | 0 | 73 | 1 | 148 | 0 | 0 | 0 | 170 | 1606 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 99.754236 | 99.754236 | 0 | 85/6 | 0 | 78 | 1 | 102 | 0 | 0 | 0 | 181 | 1698 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 160.883741 | 160.883741 | 0 | 85/6 | 0 | 79 | 0 | 146 | 0 | 0 | 0 | 358 | 2586 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 67.232231 | 67.232231 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 423 | 0 | 0 | 0 | completed |
| legacy-shorikov | 3.580451 | 3.580451 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 430 | 0 | completed |
| legacy-goranov | 10.26084 | 10.26084 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 784 | 0 | completed |
| legacy-bulaev | 0.173347 | 0.173347 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
## d5-ill-conditioned-simplex-vertices-last-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 58.411603 | 58.411603 | 0 | 94/6 | 0 | 87 | 1 | 88 | 0 | 0 | 0 | 96 | 934 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.267912 | 1.267912 | 0 | 95/6 | 0 | 87 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 56.702638 | 56.702638 | 0 | 93/6 | 0 | 85 | 2 | 88 | 0 | 0 | 0 | 96 | 874 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 55.883531 | 55.883531 | 0 | 92/6 | 0 | 86 | 0 | 86 | 0 | 0 | 0 | 95 | 924 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 66.293135 | 66.293135 | 0 | 87/6 | 0 | 80 | 1 | 97 | 0 | 0 | 0 | 111 | 884 | 421 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 68.57683 | 68.57683 | 0 | 87/6 | 0 | 80 | 1 | 97 | 0 | 0 | 0 | 111 | 884 | 433 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 97.544016 | 97.544016 | 0 | 80/6 | 0 | 73 | 1 | 148 | 0 | 0 | 0 | 170 | 1606 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 150.306657 | 150.306657 | 0 | 80/6 | 0 | 73 | 1 | 148 | 0 | 0 | 0 | 170 | 1606 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 128.214229 | 128.214229 | 0 | 93/6 | 0 | 86 | 1 | 110 | 0 | 0 | 0 | 188 | 1797 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 163.53243 | 163.53243 | 0 | 85/6 | 0 | 79 | 0 | 146 | 0 | 0 | 0 | 358 | 2586 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 79.466318 | 79.466318 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 431 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.178927 | 4.178927 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 437 | 0 | completed |
| legacy-goranov | 9.334804 | 9.334804 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 798 | 0 | completed |
| legacy-bulaev | 0.787818 | 0.787818 | 0 | 12/6 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 540 | completed |
## d6-simplex-shuffled-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 196.522446 | 196.522446 | 0 | 92/7 | 0 | 84 | 1 | 86 | 0 | 0 | 0 | 96 | 1172 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 155.054307 | 155.054307 | 0 | 92/7 | 0 | 84 | 1 | 86 | 0 | 0 | 0 | 96 | 1172 | 5 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 142.274265 | 142.274265 | 0 | 90/7 | 0 | 82 | 1 | 84 | 0 | 0 | 0 | 96 | 1162 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 261.758732 | 261.758732 | 0 | 92/7 | 0 | 84 | 1 | 172 | 0 | 0 | 0 | 188 | 2323 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 129.399099 | 129.399099 | 0 | 92/7 | 0 | 84 | 1 | 87 | 0 | 0 | 0 | 97 | 1172 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 119.963093 | 119.963093 | 0 | 92/7 | 0 | 84 | 1 | 88 | 0 | 0 | 0 | 98 | 1172 | 31 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.933738 | 25.933738 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 522 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 29.498195 | 29.498195 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 522 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 121.521758 | 121.521758 | 0 | 91/7 | 0 | 83 | 1 | 132 | 0 | 0 | 0 | 187 | 2086 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 243.450415 | 243.450415 | 0 | 86/7 | 0 | 78 | 1 | 122 | 0 | 0 | 0 | 360 | 2962 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 195.998701 | 195.998701 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 685 | 0 | 0 | 0 | completed |
| legacy-shorikov | 12.931669 | 12.931669 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 685 | 0 | completed |
| legacy-goranov | 33.226851 | 33.226851 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 153 | 1071 | 0 | completed |
| legacy-bulaev | 1.561248 | 1.561248 | 0 | 8/7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 21 | 190 | completed |
## d6-simplex-vertices-first-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 131.920256 | 131.920256 | 0 | 92/7 | 0 | 84 | 1 | 86 | 0 | 0 | 0 | 96 | 1187 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.792006 | 1.792006 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 132.970751 | 132.970751 | 0 | 93/7 | 0 | 86 | 0 | 86 | 0 | 0 | 0 | 96 | 1195 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 3.96109 | 3.96109 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 11 | 7 | 0 | 0 | 0 | 0 | complete |
| a43-order | 154.590277 | 154.590277 | 0 | 92/7 | 0 | 84 | 1 | 87 | 0 | 0 | 0 | 97 | 1187 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 121.113182 | 121.113182 | 0 | 92/7 | 0 | 84 | 1 | 87 | 0 | 0 | 0 | 97 | 1187 | 24 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 71.891602 | 71.891602 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 69.925758 | 69.925758 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 48.005561 | 48.005561 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 485 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 270.554565 | 270.554565 | 0 | 86/7 | 0 | 78 | 1 | 122 | 0 | 0 | 0 | 360 | 2962 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 185.621783 | 185.621783 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 665 | 0 | 0 | 0 | completed |
| legacy-shorikov | 15.217318 | 15.217318 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 683 | 0 | completed |
| legacy-goranov | 12.510382 | 12.510382 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 769 | 0 | completed |
| legacy-bulaev | 0.222587 | 0.222587 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
## d6-simplex-vertices-last-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 99.875691 | 99.875691 | 0 | 95/7 | 0 | 86 | 2 | 89 | 0 | 0 | 0 | 96 | 1219 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 3.522063 | 3.522063 | 0 | 96/7 | 0 | 87 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 0 | complete |
| ordered | 107.089393 | 107.089393 | 0 | 93/7 | 0 | 86 | 0 | 86 | 0 | 0 | 0 | 96 | 1185 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 81.528891 | 81.528891 | 0 | 95/7 | 0 | 86 | 2 | 89 | 0 | 0 | 0 | 96 | 1219 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 102.035486 | 102.035486 | 0 | 95/7 | 0 | 86 | 2 | 90 | 0 | 0 | 0 | 97 | 1219 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 90.884649 | 90.884649 | 0 | 95/7 | 0 | 86 | 2 | 91 | 0 | 0 | 0 | 98 | 1219 | 27 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 43.33313 | 43.33313 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 527 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 45.581065 | 45.581065 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 527 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 182.046292 | 182.046292 | 0 | 93/7 | 0 | 85 | 1 | 114 | 0 | 0 | 0 | 189 | 1985 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 137.861787 | 137.861787 | 0 | 86/7 | 0 | 78 | 1 | 122 | 0 | 0 | 0 | 360 | 2962 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 125.391914 | 125.391914 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 683 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.946271 | 9.946271 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 695 | 0 | completed |
| legacy-goranov | 19.466088 | 19.466088 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 175 | 1299 | 0 | completed |
| legacy-bulaev | 2.442795 | 2.442795 | 0 | 8/7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 28 | 274 | completed |
## d6-cube-shuffled-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 67.351451 | 67.351451 | 0 | 82/64 | 0 | 17 | 1 | 19 | 0 | 0 | 0 | 96 | 1030 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.449431 | 1.449431 | 0 | 96/64 | 0 | 30 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | complete |
| ordered | 99.477522 | 99.477522 | 0 | 84/64 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 96 | 1074 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 114.253089 | 114.253089 | 0 | 82/64 | 0 | 17 | 1 | 19 | 0 | 0 | 0 | 96 | 1030 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 116.295899 | 116.295899 | 0 | 83/64 | 0 | 19 | 0 | 21 | 0 | 0 | 0 | 102 | 979 | 204 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 73.4833 | 73.4833 | 0 | 74/64 | 0 | 10 | 0 | 11 | 0 | 0 | 0 | 104 | 882 | 340 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 76.57814 | 76.57814 | 0 | 65/64 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 157 | 1388 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 155.430476 | 155.430476 | 0 | 65/64 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 157 | 1388 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 236.053238 | 236.053238 | 0 | 75/64 | 0 | 11 | 0 | 16 | 0 | 0 | 0 | 179 | 1684 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 556.343072 | 556.343072 | 0 | 71/64 | 0 | 7 | 0 | 9 | 0 | 0 | 0 | 357 | 2603 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 356.540845 | 356.540845 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1047 | 0 | 0 | 0 | completed |
| legacy-shorikov | 35.220911 | 35.220911 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 905 | 0 | completed |
| legacy-goranov | 49.743231 | 49.743231 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1545 | 0 | completed |
| legacy-bulaev | 39.793188 | 39.793188 | 0 | 65/64 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 524 | 2153 | completed |
## d6-cube-vertices-first-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 58.19223 | 58.19223 | 0 | 77/64 | 0 | 13 | 0 | 13 | 0 | 0 | 0 | 96 | 954 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.156023 | 2.156023 | 0 | 94/64 | 0 | 28 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 38 | 0 | 0 | 0 | 0 | complete |
| ordered | 121.437529 | 121.437529 | 0 | 78/64 | 0 | 14 | 0 | 14 | 0 | 0 | 0 | 96 | 965 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 156.097817 | 156.097817 | 0 | 77/64 | 0 | 13 | 0 | 13 | 0 | 0 | 0 | 94 | 970 | 38 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 146.279007 | 146.279007 | 0 | 78/64 | 0 | 14 | 0 | 15 | 0 | 0 | 0 | 158 | 1068 | 1086 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 245.660775 | 245.660775 | 0 | 82/64 | 0 | 18 | 0 | 19 | 0 | 0 | 0 | 138 | 1006 | 877 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 81.661521 | 81.661521 | 0 | 65/64 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 157 | 1314 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 93.511198 | 93.511198 | 0 | 65/64 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 157 | 1314 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 96.086622 | 96.086622 | 0 | 66/64 | 0 | 2 | 0 | 8 | 0 | 0 | 0 | 165 | 1323 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 268.438772 | 268.438772 | 0 | 71/64 | 0 | 7 | 0 | 9 | 0 | 0 | 0 | 357 | 2603 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 219.056415 | 219.056415 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 737 | 0 | 0 | 0 | completed |
| legacy-shorikov | 14.991031 | 14.991031 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 927 | 0 | completed |
| legacy-goranov | 16.335908 | 16.335908 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1423 | 0 | completed |
| legacy-bulaev | 13.313774 | 13.313774 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 76 | 703 | 2038 | completed |
## d6-cube-vertices-last-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 65.810038 | 65.810038 | 0 | 86/64 | 0 | 22 | 0 | 23 | 0 | 0 | 0 | 96 | 1000 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.394815 | 1.394815 | 0 | 96/64 | 0 | 30 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 | 0 | 0 | 0 | complete |
| ordered | 70.215672 | 70.215672 | 0 | 84/64 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 96 | 974 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 55.040678 | 55.040678 | 0 | 86/64 | 0 | 22 | 0 | 23 | 0 | 0 | 0 | 96 | 1000 | 17 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 119.423424 | 119.423424 | 0 | 78/64 | 0 | 13 | 1 | 16 | 0 | 0 | 0 | 97 | 946 | 27 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 60.587391 | 60.587391 | 0 | 78/64 | 0 | 13 | 1 | 16 | 0 | 0 | 0 | 97 | 946 | 16 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 84.186031 | 84.186031 | 0 | 66/64 | 0 | 2 | 0 | 6 | 0 | 0 | 0 | 158 | 1345 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 156.974683 | 156.974683 | 0 | 66/64 | 0 | 2 | 0 | 6 | 0 | 0 | 0 | 158 | 1345 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 160.392193 | 160.392193 | 0 | 83/64 | 0 | 19 | 0 | 21 | 0 | 0 | 0 | 188 | 1836 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 257.265445 | 257.265445 | 0 | 71/64 | 0 | 7 | 0 | 9 | 0 | 0 | 0 | 357 | 2603 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 369.885838 | 369.885838 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1162 | 0 | 0 | 0 | completed |
| legacy-shorikov | 18.468604 | 18.468604 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 912 | 0 | completed |
| legacy-goranov | 66.783006 | 66.783006 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1734 | 0 | completed |
| legacy-bulaev | 5.425327 | 5.425327 | 0 | 66/64 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 353 | 1844 | completed |
## d6-crosspolytope-shuffled-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 55.703339 | 55.703339 | 0 | 88/12 | 0 | 76 | 0 | 76 | 0 | 0 | 0 | 96 | 687 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.706101 | 1.706101 | 0 | 94/12 | 0 | 80 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 0 | complete |
| ordered | 75.170754 | 75.170754 | 0 | 91/12 | 0 | 79 | 0 | 79 | 0 | 0 | 0 | 96 | 764 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 76.077094 | 76.077094 | 0 | 86/12 | 0 | 74 | 0 | 74 | 0 | 0 | 0 | 94 | 661 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 105.406481 | 105.406481 | 0 | 88/12 | 0 | 76 | 0 | 77 | 0 | 0 | 0 | 97 | 687 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 86.766554 | 86.766554 | 0 | 88/12 | 0 | 76 | 0 | 77 | 0 | 0 | 0 | 97 | 687 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.664358 | 25.664358 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 334 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.607923 | 26.607923 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 334 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 42.505013 | 42.505013 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 338 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 180.272304 | 180.272304 | 0 | 83/12 | 0 | 71 | 0 | 158 | 0 | 0 | 0 | 362 | 2129 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 112.428257 | 112.428257 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 676 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.358412 | 9.358412 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 686 | 0 | completed |
| legacy-goranov | 30.346356 | 30.346356 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1480 | 0 | completed |
| legacy-bulaev | 0.976601 | 0.976601 | 0 | 14/12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 63 | 406 | completed |
## d6-crosspolytope-vertices-first-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 45.399058 | 45.399058 | 0 | 88/12 | 0 | 76 | 0 | 76 | 0 | 0 | 0 | 96 | 681 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.586813 | 0.586813 | 0 | 64/12 | 0 | 51 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 42.387051 | 42.387051 | 0 | 86/12 | 0 | 74 | 0 | 74 | 0 | 0 | 0 | 96 | 690 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 25.262137 | 25.262137 | 0 | 61/12 | 0 | 49 | 0 | 49 | 0 | 0 | 0 | 64 | 463 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 48.741347 | 48.741347 | 0 | 91/12 | 0 | 79 | 0 | 80 | 0 | 0 | 0 | 97 | 719 | 51 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.501222 | 52.501222 | 0 | 91/12 | 0 | 79 | 0 | 80 | 0 | 0 | 0 | 97 | 719 | 55 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 27.204374 | 27.204374 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.857817 | 26.857817 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 24.992826 | 24.992826 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 402 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 177.820221 | 177.820221 | 0 | 83/12 | 0 | 71 | 0 | 158 | 0 | 0 | 0 | 362 | 2129 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 106.564112 | 106.564112 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 658 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.966106 | 9.966106 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 678 | 0 | completed |
| legacy-goranov | 18.356159 | 18.356159 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 0.762186 | 0.762186 | 0 | 13/12 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 77 | 410 | completed |
## d6-crosspolytope-vertices-last-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 46.2556 | 46.2556 | 0 | 92/12 | 0 | 80 | 0 | 80 | 0 | 0 | 0 | 96 | 682 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 43.688976 | 43.688976 | 0 | 92/12 | 0 | 80 | 0 | 80 | 0 | 0 | 0 | 96 | 682 | 8 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 45.626044 | 45.626044 | 0 | 90/12 | 0 | 78 | 0 | 78 | 0 | 0 | 0 | 96 | 744 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 93.997089 | 93.997089 | 0 | 88/12 | 0 | 76 | 0 | 156 | 0 | 0 | 0 | 188 | 1386 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 60.388971 | 60.388971 | 0 | 92/12 | 0 | 80 | 0 | 81 | 0 | 0 | 0 | 97 | 682 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 64.903628 | 64.903628 | 0 | 92/12 | 0 | 80 | 0 | 82 | 0 | 0 | 0 | 98 | 682 | 21 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 31.000847 | 31.000847 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 55.993462 | 55.993462 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 398 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 41.533511 | 41.533511 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 403 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 249.480645 | 249.480645 | 0 | 83/12 | 0 | 71 | 0 | 158 | 0 | 0 | 0 | 362 | 2129 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 118.811189 | 118.811189 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 680 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.107194 | 7.107194 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 666 | 0 | completed |
| legacy-goranov | 22.809145 | 22.809145 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 1.126133 | 1.126133 | 0 | 13/12 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 77 | 410 | completed |
## d6-sphere-shuffled-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 58.506518 | 58.506518 | 0 | 87/32 | 0 | 45 | 10 | 55 | 0 | 0 | 0 | 96 | 787 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.420796 | 1.420796 | 0 | 93/32 | 0 | 46 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 0 | complete |
| ordered | 49.691408 | 49.691408 | 0 | 87/32 | 0 | 44 | 11 | 56 | 0 | 0 | 0 | 96 | 802 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 47.226055 | 47.226055 | 0 | 85/32 | 0 | 45 | 8 | 53 | 0 | 0 | 0 | 93 | 781 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 117.408831 | 117.408831 | 0 | 80/32 | 0 | 43 | 5 | 99 | 0 | 0 | 0 | 171 | 717 | 1702 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 127.852867 | 127.852867 | 0 | 80/32 | 0 | 43 | 5 | 99 | 0 | 0 | 0 | 171 | 717 | 1705 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 71.680888 | 71.680888 | 0 | 84/32 | 0 | 44 | 8 | 104 | 0 | 0 | 0 | 173 | 1372 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 77.314205 | 77.314205 | 0 | 84/32 | 0 | 44 | 8 | 104 | 0 | 0 | 0 | 173 | 1372 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 74.713009 | 74.713009 | 0 | 83/32 | 0 | 43 | 8 | 106 | 0 | 0 | 0 | 181 | 1358 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 213.988468 | 213.988468 | 0 | 73/32 | 0 | 39 | 2 | 94 | 0 | 0 | 0 | 327 | 2076 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 160.920128 | 160.920128 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 745 | 0 | 0 | 0 | completed |
| legacy-shorikov | 14.071141 | 14.071141 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 13.379495 | 13.379495 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1102 | 0 | completed |
| legacy-bulaev | 1.983304 | 1.983304 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 452 | completed |
## d6-sphere-vertices-first-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 47.520997 | 47.520997 | 0 | 90/32 | 0 | 46 | 12 | 58 | 0 | 0 | 0 | 96 | 781 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.691644 | 1.691644 | 0 | 95/32 | 0 | 46 | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | complete |
| ordered | 53.625608 | 53.625608 | 0 | 89/32 | 0 | 43 | 14 | 57 | 0 | 0 | 0 | 96 | 809 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 55.67191 | 55.67191 | 0 | 85/32 | 0 | 45 | 8 | 53 | 0 | 0 | 0 | 95 | 800 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 73.308417 | 73.308417 | 0 | 90/32 | 0 | 46 | 12 | 59 | 0 | 0 | 0 | 110 | 779 | 226 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 72.908012 | 72.908012 | 0 | 90/32 | 0 | 46 | 12 | 59 | 0 | 0 | 0 | 102 | 779 | 99 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 85.087133 | 85.087133 | 0 | 82/32 | 0 | 43 | 7 | 100 | 0 | 0 | 0 | 171 | 1315 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 114.525613 | 114.525613 | 0 | 82/32 | 0 | 43 | 7 | 100 | 0 | 0 | 0 | 171 | 1315 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 106.487635 | 106.487635 | 0 | 83/32 | 0 | 45 | 6 | 102 | 0 | 0 | 0 | 177 | 1360 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 244.007126 | 244.007126 | 0 | 73/32 | 0 | 39 | 2 | 94 | 0 | 0 | 0 | 327 | 2076 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 109.032958 | 109.032958 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 745 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.232067 | 9.232067 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 10.690578 | 10.690578 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.783277 | 1.783277 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
## d6-sphere-vertices-last-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 72.691013 | 72.691013 | 0 | 86/32 | 0 | 45 | 9 | 55 | 0 | 0 | 0 | 96 | 791 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 131.7284 | 131.7284 | 0 | 86/32 | 0 | 45 | 9 | 55 | 0 | 0 | 0 | 96 | 791 | 7 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 49.587832 | 49.587832 | 0 | 89/32 | 0 | 43 | 14 | 57 | 0 | 0 | 0 | 96 | 809 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 87.485787 | 87.485787 | 0 | 83/32 | 0 | 44 | 7 | 106 | 0 | 0 | 0 | 182 | 1514 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 48.701467 | 48.701467 | 0 | 86/32 | 0 | 45 | 9 | 57 | 0 | 0 | 0 | 98 | 791 | 17 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 49.903308 | 49.903308 | 0 | 86/32 | 0 | 45 | 9 | 57 | 0 | 0 | 0 | 98 | 791 | 20 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 86.891711 | 86.891711 | 0 | 82/32 | 0 | 43 | 7 | 100 | 0 | 0 | 0 | 171 | 1316 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 79.387326 | 79.387326 | 0 | 82/32 | 0 | 43 | 7 | 100 | 0 | 0 | 0 | 171 | 1316 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 78.03267 | 78.03267 | 0 | 83/32 | 0 | 45 | 6 | 102 | 0 | 0 | 0 | 177 | 1360 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 223.887805 | 223.887805 | 0 | 73/32 | 0 | 39 | 2 | 94 | 0 | 0 | 0 | 327 | 2076 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 196.477538 | 196.477538 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 747 | 0 | 0 | 0 | completed |
| legacy-shorikov | 7.06452 | 7.06452 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 721 | 0 | completed |
| legacy-goranov | 20.669536 | 20.669536 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.915417 | 1.915417 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
## d6-affine-slice-shuffled-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 69.828957 | 69.828957 | 0 | 83/16 | 0 | 63 | 4 | 67 | 0 | 0 | 0 | 96 | 630 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.96284 | 1.96284 | 0 | 96/16 | 0 | 72 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | complete |
| ordered | 48.841919 | 48.841919 | 0 | 86/16 | 0 | 65 | 5 | 70 | 0 | 0 | 0 | 96 | 677 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 116.642246 | 116.642246 | 0 | 83/16 | 0 | 63 | 4 | 67 | 0 | 0 | 0 | 96 | 630 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 129.583133 | 129.583133 | 0 | 83/16 | 0 | 63 | 4 | 68 | 0 | 0 | 0 | 97 | 630 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 98.959573 | 98.959573 | 0 | 83/16 | 0 | 63 | 4 | 68 | 0 | 0 | 0 | 97 | 630 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 84.780736 | 84.780736 | 0 | 17/16 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 107 | 574 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 81.929994 | 81.929994 | 0 | 17/16 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 107 | 574 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 81.353798 | 81.353798 | 0 | 88/16 | 0 | 67 | 5 | 116 | 0 | 0 | 0 | 187 | 1240 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 121.623727 | 121.623727 | 0 | 76/16 | 0 | 60 | 0 | 126 | 0 | 0 | 0 | 337 | 1912 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 114.254486 | 114.254486 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 657 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.048942 | 9.048942 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 593 | 0 | completed |
| legacy-goranov | 17.782267 | 17.782267 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 823 | 0 | completed |
| legacy-bulaev | 4.078425 | 4.078425 | 0 | 20/16 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 117 | 946 | completed |
## d6-affine-slice-vertices-first-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 82.605855 | 82.605855 | 0 | 86/16 | 0 | 65 | 5 | 70 | 0 | 0 | 0 | 96 | 698 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.753665 | 0.753665 | 0 | 96/16 | 0 | 72 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 65.65443 | 65.65443 | 0 | 90/16 | 0 | 69 | 5 | 74 | 0 | 0 | 0 | 96 | 687 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 53.982012 | 53.982012 | 0 | 86/16 | 0 | 65 | 5 | 70 | 0 | 0 | 0 | 96 | 698 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 68.763308 | 68.763308 | 0 | 87/16 | 0 | 68 | 3 | 72 | 0 | 0 | 0 | 96 | 665 | 20 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 42.033999 | 42.033999 | 0 | 86/16 | 0 | 65 | 5 | 71 | 0 | 0 | 0 | 97 | 698 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 61.799779 | 61.799779 | 0 | 74/16 | 0 | 54 | 4 | 117 | 0 | 0 | 0 | 165 | 1106 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 61.679371 | 61.679371 | 0 | 74/16 | 0 | 54 | 4 | 117 | 0 | 0 | 0 | 165 | 1106 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 69.515646 | 69.515646 | 0 | 65/16 | 0 | 49 | 0 | 99 | 0 | 0 | 0 | 160 | 1020 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 157.460085 | 157.460085 | 0 | 76/16 | 0 | 60 | 0 | 126 | 0 | 0 | 0 | 337 | 1912 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 129.958534 | 129.958534 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 481 | 0 | 0 | 0 | completed |
| legacy-shorikov | 9.104117 | 9.104117 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 536 | 0 | completed |
| legacy-goranov | 8.080233 | 8.080233 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 677 | 0 | completed |
| legacy-bulaev | 3.397326 | 3.397326 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 36 | 199 | 1069 | completed |
## d6-affine-slice-vertices-last-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 48.817824 | 48.817824 | 0 | 92/16 | 0 | 72 | 4 | 76 | 0 | 0 | 0 | 96 | 703 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 48.725144 | 48.725144 | 0 | 92/16 | 0 | 72 | 4 | 76 | 0 | 0 | 0 | 96 | 703 | 6 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 40.361213 | 40.361213 | 0 | 90/16 | 0 | 69 | 5 | 74 | 0 | 0 | 0 | 96 | 667 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 85.827389 | 85.827389 | 0 | 89/16 | 0 | 70 | 3 | 149 | 0 | 0 | 0 | 188 | 1408 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 41.936011 | 41.936011 | 0 | 92/16 | 0 | 72 | 4 | 77 | 0 | 0 | 0 | 97 | 703 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 58.922987 | 58.922987 | 0 | 92/16 | 0 | 72 | 4 | 77 | 0 | 0 | 0 | 97 | 703 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 85.404495 | 85.404495 | 0 | 61/16 | 0 | 43 | 2 | 91 | 0 | 0 | 0 | 152 | 976 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 69.213649 | 69.213649 | 0 | 61/16 | 0 | 43 | 2 | 91 | 0 | 0 | 0 | 152 | 976 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 105.685499 | 105.685499 | 0 | 88/16 | 0 | 68 | 4 | 89 | 0 | 0 | 0 | 188 | 1285 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 157.772489 | 157.772489 | 0 | 76/16 | 0 | 60 | 0 | 126 | 0 | 0 | 0 | 337 | 1912 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 150.419731 | 150.419731 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 857 | 0 | 0 | 0 | completed |
| legacy-shorikov | 13.18282 | 13.18282 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 537 | 0 | completed |
| legacy-goranov | 18.899948 | 18.899948 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 166 | 1097 | 0 | completed |
| legacy-bulaev | 1.346763 | 1.346763 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 131 | 1092 | completed |
## d6-ill-conditioned-simplex-shuffled-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 52.407983 | 52.407983 | 0 | 93/7 | 0 | 86 | 0 | 86 | 0 | 0 | 0 | 96 | 1123 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 60.987725 | 60.987725 | 0 | 93/7 | 0 | 86 | 0 | 86 | 0 | 0 | 0 | 96 | 1123 | 6 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 53.713889 | 53.713889 | 0 | 92/7 | 0 | 85 | 0 | 85 | 0 | 0 | 0 | 96 | 1066 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 101.111267 | 101.111267 | 0 | 92/7 | 0 | 85 | 0 | 171 | 0 | 0 | 0 | 189 | 2209 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 61.195296 | 61.195296 | 0 | 89/7 | 0 | 82 | 0 | 87 | 0 | 0 | 0 | 100 | 1062 | 172 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 61.733289 | 61.733289 | 0 | 90/7 | 0 | 82 | 1 | 89 | 0 | 0 | 0 | 101 | 1069 | 194 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 84.418675 | 84.418675 | 0 | 81/7 | 0 | 74 | 0 | 149 | 0 | 0 | 0 | 171 | 1689 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 83.118845 | 83.118845 | 0 | 81/7 | 0 | 74 | 0 | 149 | 0 | 0 | 0 | 171 | 1689 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 97.319264 | 97.319264 | 0 | 91/7 | 0 | 84 | 0 | 100 | 0 | 0 | 0 | 188 | 2021 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 160.094038 | 160.094038 | 0 | 86/7 | 0 | 79 | 0 | 147 | 0 | 0 | 0 | 361 | 2747 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 88.77542 | 88.77542 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 496 | 0 | 0 | 0 | completed |
| legacy-shorikov | 4.941742 | 4.941742 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 499 | 0 | completed |
| legacy-goranov | 12.027284 | 12.027284 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 911 | 0 | completed |
| legacy-bulaev | 0.235647 | 0.235647 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 14 | 157 | completed |
## d6-ill-conditioned-simplex-vertices-first-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 79.987339 | 79.987339 | 0 | 91/7 | 0 | 84 | 0 | 84 | 0 | 0 | 0 | 96 | 1151 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 3.840962 | 3.840962 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | complete |
| ordered | 58.919424 | 58.919424 | 0 | 89/7 | 0 | 82 | 0 | 82 | 0 | 0 | 0 | 96 | 1048 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 7.28124 | 7.28124 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 6 | 7 | 0 | 0 | 0 | 0 | complete |
| a43-order | 58.809842 | 58.809842 | 0 | 91/7 | 0 | 84 | 0 | 85 | 0 | 0 | 0 | 97 | 1151 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 59.049959 | 59.049959 | 0 | 91/7 | 0 | 84 | 0 | 85 | 0 | 0 | 0 | 97 | 1151 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 88.727718 | 88.727718 | 0 | 79/7 | 0 | 71 | 1 | 146 | 0 | 0 | 0 | 170 | 1643 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 86.924747 | 86.924747 | 0 | 79/7 | 0 | 71 | 1 | 146 | 0 | 0 | 0 | 170 | 1643 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 89.869844 | 89.869844 | 0 | 85/7 | 0 | 77 | 1 | 95 | 0 | 0 | 0 | 183 | 2088 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 155.339891 | 155.339891 | 0 | 86/7 | 0 | 79 | 0 | 147 | 0 | 0 | 0 | 361 | 2747 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 81.105929 | 81.105929 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 490 | 0 | 0 | 0 | completed |
| legacy-shorikov | 6.625353 | 6.625353 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 498 | 0 | completed |
| legacy-goranov | 17.465883 | 17.465883 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 899 | 0 | completed |
| legacy-bulaev | 0.201285 | 0.201285 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
## d6-ill-conditioned-simplex-vertices-last-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 57.889813 | 57.889813 | 0 | 93/7 | 0 | 85 | 1 | 87 | 0 | 0 | 0 | 96 | 1107 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.871279 | 0.871279 | 0 | 96/7 | 0 | 87 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 0 | complete |
| ordered | 54.041309 | 54.041309 | 0 | 89/7 | 0 | 82 | 0 | 82 | 0 | 0 | 0 | 96 | 1048 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 52.54655 | 52.54655 | 0 | 93/7 | 0 | 85 | 1 | 87 | 0 | 0 | 0 | 96 | 1107 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 62.712544 | 62.712544 | 0 | 93/7 | 0 | 85 | 1 | 94 | 0 | 0 | 0 | 103 | 1107 | 183 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 92.392608 | 92.392608 | 0 | 93/7 | 0 | 85 | 1 | 94 | 0 | 0 | 0 | 103 | 1107 | 202 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 107.412413 | 107.412413 | 0 | 79/7 | 0 | 71 | 1 | 146 | 0 | 0 | 0 | 170 | 1643 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 95.682027 | 95.682027 | 0 | 79/7 | 0 | 71 | 1 | 146 | 0 | 0 | 0 | 170 | 1643 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 132.570485 | 132.570485 | 0 | 95/7 | 0 | 87 | 1 | 103 | 0 | 0 | 0 | 189 | 1987 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 238.909147 | 238.909147 | 0 | 86/7 | 0 | 79 | 0 | 147 | 0 | 0 | 0 | 361 | 2747 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 79.596573 | 79.596573 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | completed |
| legacy-shorikov | 8.926998 | 8.926998 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 509 | 0 | completed |
| legacy-goranov | 8.909188 | 8.909188 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 912 | 0 | completed |
| legacy-bulaev | 1.093237 | 1.093237 | 0 | 12/7 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 50 | 418 | completed |
## d8-simplex-shuffled-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 61.37507 | 61.37507 | 0 | 84/9 | 0 | 74 | 1 | 76 | 0 | 0 | 0 | 96 | 1278 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.88343 | 1.88343 | 0 | 96/9 | 0 | 85 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 | 0 | 0 | 0 | complete |
| ordered | 51.801126 | 51.801126 | 0 | 88/9 | 0 | 78 | 1 | 80 | 0 | 0 | 0 | 96 | 1291 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 60.976621 | 60.976621 | 0 | 84/9 | 0 | 74 | 1 | 76 | 0 | 0 | 0 | 96 | 1278 | 22 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 56.543888 | 56.543888 | 0 | 80/9 | 0 | 70 | 1 | 75 | 0 | 0 | 0 | 98 | 1285 | 112 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 64.564615 | 64.564615 | 0 | 82/9 | 0 | 73 | 0 | 77 | 0 | 0 | 0 | 98 | 1300 | 109 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 28.685723 | 28.685723 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 561 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 44.45633 | 44.45633 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 561 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 164.251383 | 164.251383 | 0 | 88/9 | 0 | 78 | 1 | 115 | 0 | 0 | 0 | 188 | 2329 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 183.060257 | 183.060257 | 0 | 76/9 | 0 | 67 | 0 | 96 | 0 | 0 | 0 | 345 | 3054 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 204.500081 | 204.500081 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 893 | 0 | 0 | 0 | completed |
| legacy-shorikov | 24.76591 | 24.76591 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 913 | 0 | completed |
| legacy-goranov | 21.02105 | 21.02105 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1429 | 0 | completed |
| legacy-bulaev | 0.619987 | 0.619987 | 0 | 10/9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 37 | 247 | completed |
## d8-simplex-vertices-first-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 65.488275 | 65.488275 | 0 | 83/9 | 0 | 73 | 1 | 75 | 0 | 0 | 0 | 96 | 1340 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.278807 | 1.278807 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 71.257435 | 71.257435 | 0 | 88/9 | 0 | 77 | 2 | 80 | 0 | 0 | 0 | 96 | 1312 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 5.373854 | 5.373854 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 11 | 9 | 0 | 0 | 0 | 0 | complete |
| a43-order | 70.870162 | 70.870162 | 0 | 83/9 | 0 | 73 | 1 | 76 | 0 | 0 | 0 | 97 | 1340 | 13 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 65.512232 | 65.512232 | 0 | 83/9 | 0 | 73 | 1 | 76 | 0 | 0 | 0 | 97 | 1340 | 17 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 24.512313 | 24.512313 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 535 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 26.564481 | 26.564481 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 535 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 30.12824 | 30.12824 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 537 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 166.249354 | 166.249354 | 0 | 76/9 | 0 | 67 | 0 | 96 | 0 | 0 | 0 | 345 | 3054 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 156.572323 | 156.572323 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 855 | 0 | 0 | 0 | completed |
| legacy-shorikov | 14.798266 | 14.798266 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 881 | 0 | completed |
| legacy-goranov | 12.288494 | 12.288494 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 920 | 0 | completed |
| legacy-bulaev | 0.351655 | 0.351655 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
## d8-simplex-vertices-last-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 56.19768 | 56.19768 | 0 | 91/9 | 0 | 81 | 1 | 83 | 0 | 0 | 0 | 96 | 1376 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.123895 | 2.123895 | 0 | 96/9 | 0 | 85 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 | 0 | 0 | 0 | complete |
| ordered | 83.651949 | 83.651949 | 0 | 85/9 | 0 | 74 | 2 | 77 | 0 | 0 | 0 | 96 | 1300 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 60.499739 | 60.499739 | 0 | 91/9 | 0 | 81 | 1 | 83 | 0 | 0 | 0 | 96 | 1376 | 22 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 57.347071 | 57.347071 | 0 | 91/9 | 0 | 81 | 1 | 84 | 0 | 0 | 0 | 97 | 1376 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 56.584396 | 56.584396 | 0 | 91/9 | 0 | 81 | 1 | 84 | 0 | 0 | 0 | 97 | 1376 | 19 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.838124 | 25.838124 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 554 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 28.281687 | 28.281687 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 554 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 90.207252 | 90.207252 | 0 | 89/9 | 0 | 80 | 0 | 101 | 0 | 0 | 0 | 187 | 2290 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 142.131159 | 142.131159 | 0 | 76/9 | 0 | 67 | 0 | 96 | 0 | 0 | 0 | 345 | 3054 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 141.181797 | 141.181797 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 888 | 0 | 0 | 0 | completed |
| legacy-shorikov | 11.876077 | 11.876077 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 880 | 0 | completed |
| legacy-goranov | 26.775613 | 26.775613 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 165 | 1823 | 0 | completed |
| legacy-bulaev | 1.506353 | 1.506353 | 0 | 10/9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 56 | 405 | completed |
## d8-cube-shuffled-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 895.030411 | 895.030411 | 0 | 258/256 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 264 | 4836 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 687.241121 | 687.241121 | 0 | 258/256 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 264 | 4836 | 11 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 657.257384 | 657.257384 | 0 | 260/256 | 0 | 4 | 0 | 4 | 0 | 0 | 0 | 264 | 4852 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 580.842255 | 580.842255 | 0 | 258/256 | 0 | 2 | 0 | 4 | 0 | 0 | 0 | 522 | 9730 | 11 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 545.885767 | 545.885767 | 0 | 258/256 | 0 | 2 | 0 | 3 | 0 | 0 | 0 | 277 | 4836 | 417 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 351.13179 | 351.13179 | 0 | 258/256 | 0 | 2 | 0 | 3 | 0 | 0 | 0 | 267 | 4836 | 123 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 590.944344 | 590.944344 | 0 | 257/256 | 0 | 1 | 0 | 3 | 0 | 0 | 0 | 513 | 8532 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 807.055172 | 807.055172 | 0 | 257/256 | 0 | 1 | 0 | 3 | 0 | 0 | 0 | 513 | 8532 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 450.022569 | 450.022569 | 0 | 260/256 | 0 | 4 | 0 | 7 | 0 | 0 | 0 | 523 | 8173 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 874.22615 | 874.22615 | 0 | 257/256 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1442 | 15013 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 2147.662777 | 2147.662777 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4152 | 0 | 0 | 0 | completed |
| legacy-shorikov | 267.991992 | 267.991992 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3714 | 0 | completed |
| legacy-goranov | 500.225291 | 500.225291 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 514 | 7483 | 0 | completed |
| legacy-bulaev | 255.541884 | 255.541884 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 233 | 3589 | 1825 | completed |
## d8-cube-vertices-first-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 276.261357 | 276.261357 | 0 | 261/256 | 0 | 5 | 0 | 5 | 0 | 0 | 0 | 264 | 4619 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 17.684069 | 17.684069 | 0 | 264/256 | 0 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 0 | 0 | 0 | 0 | complete |
| ordered | 344.21317 | 344.21317 | 0 | 260/256 | 0 | 4 | 0 | 4 | 0 | 0 | 0 | 264 | 4637 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 380.805149 | 380.805149 | 0 | 261/256 | 0 | 5 | 0 | 5 | 0 | 0 | 0 | 264 | 4619 | 178 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 973.498267 | 973.498267 | 0 | 258/256 | 0 | 2 | 0 | 4 | 0 | 0 | 0 | 520 | 4590 | 8167 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 431.757764 | 431.757764 | 0 | 261/256 | 0 | 5 | 0 | 6 | 0 | 0 | 0 | 270 | 4612 | 333 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 468.288701 | 468.288701 | 0 | 259/256 | 0 | 3 | 0 | 8 | 0 | 0 | 0 | 516 | 7384 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 430.208877 | 430.208877 | 0 | 259/256 | 0 | 3 | 0 | 8 | 0 | 0 | 0 | 516 | 7384 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 936.391622 | 936.391622 | 0 | 259/256 | 0 | 3 | 0 | 8 | 0 | 0 | 0 | 523 | 7392 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 1545.651826 | 1545.651826 | 0 | 257/256 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1442 | 15013 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 1710.775396 | 1710.775396 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2889 | 0 | 0 | 0 | completed |
| legacy-shorikov | 543.65613 | 543.65613 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 608.807767 | 608.807767 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 512 | 7737 | 0 | completed |
| legacy-bulaev | 294.306579 | 294.306579 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 253 | 3432 | 1560 | completed |
## d8-cube-vertices-last-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 266.602136 | 266.602136 | 0 | 259/256 | 0 | 3 | 0 | 3 | 0 | 0 | 0 | 264 | 4660 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 9.580998 | 9.580998 | 0 | 264/256 | 0 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 65 | 0 | 0 | 0 | 0 | complete |
| ordered | 281.483305 | 281.483305 | 0 | 260/256 | 0 | 4 | 0 | 4 | 0 | 0 | 0 | 264 | 4713 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 316.277411 | 316.277411 | 0 | 259/256 | 0 | 3 | 0 | 3 | 0 | 0 | 0 | 264 | 4660 | 65 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 387.485608 | 387.485608 | 0 | 259/256 | 0 | 3 | 0 | 4 | 0 | 0 | 0 | 265 | 4655 | 29 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 318.52346 | 318.52346 | 0 | 257/256 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 264 | 4628 | 47 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 542.390454 | 542.390454 | 0 | 262/256 | 0 | 5 | 1 | 13 | 0 | 0 | 0 | 518 | 7364 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 688.966359 | 688.966359 | 0 | 262/256 | 0 | 5 | 1 | 13 | 0 | 0 | 0 | 518 | 7364 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 662.387979 | 662.387979 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 523 | 8055 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 931.157732 | 931.157732 | 0 | 257/256 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1442 | 15013 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 1778.181394 | 1778.181394 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3234 | 0 | 0 | 0 | completed |
| legacy-shorikov | 181.702669 | 181.702669 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 399.424402 | 399.424402 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 519 | 7956 | 0 | completed |
| legacy-bulaev | 209.351727 | 209.351727 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 224 | 3064 | 1560 | completed |
## d8-crosspolytope-shuffled-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 50.122333 | 50.122333 | 0 | 88/16 | 0 | 71 | 1 | 72 | 0 | 0 | 0 | 96 | 777 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 54.20453 | 54.20453 | 0 | 88/16 | 0 | 71 | 1 | 72 | 0 | 0 | 0 | 96 | 777 | 9 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 67.587098 | 67.587098 | 0 | 90/16 | 0 | 73 | 1 | 74 | 0 | 0 | 0 | 96 | 807 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 124.070154 | 124.070154 | 0 | 84/16 | 0 | 67 | 1 | 140 | 0 | 0 | 0 | 184 | 1521 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 56.194957 | 56.194957 | 0 | 88/16 | 0 | 71 | 1 | 73 | 0 | 0 | 0 | 97 | 777 | 5 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 50.575818 | 50.575818 | 0 | 88/16 | 0 | 71 | 1 | 73 | 0 | 0 | 0 | 97 | 777 | 10 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 27.951614 | 27.951614 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 320 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 44.154892 | 44.154892 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 320 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 55.966713 | 55.966713 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 111 | 324 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 251.149031 | 251.149031 | 0 | 84/16 | 0 | 68 | 0 | 141 | 0 | 0 | 0 | 366 | 2382 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 159.367121 | 159.367121 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 870 | 0 | 0 | 0 | completed |
| legacy-shorikov | 12.472178 | 12.472178 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 876 | 0 | completed |
| legacy-goranov | 35.421288 | 35.421288 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1761 | 0 | completed |
| legacy-bulaev | 2.459766 | 2.459766 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 117 | 538 | completed |
## d8-crosspolytope-vertices-first-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 50.02672 | 50.02672 | 0 | 89/16 | 0 | 72 | 1 | 73 | 0 | 0 | 0 | 96 | 784 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.710364 | 0.710364 | 0 | 68/16 | 0 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 50.616535 | 50.616535 | 0 | 87/16 | 0 | 70 | 1 | 71 | 0 | 0 | 0 | 96 | 785 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 34.943358 | 34.943358 | 0 | 63/16 | 0 | 47 | 0 | 47 | 0 | 0 | 0 | 68 | 551 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 53.396667 | 53.396667 | 0 | 89/16 | 0 | 72 | 1 | 74 | 0 | 0 | 0 | 100 | 780 | 76 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 56.145858 | 56.145858 | 0 | 89/16 | 0 | 72 | 1 | 74 | 0 | 0 | 0 | 100 | 780 | 79 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 28.473333 | 28.473333 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 506 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 25.669386 | 25.669386 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 103 | 506 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 30.387843 | 30.387843 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 111 | 508 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 149.423783 | 149.423783 | 0 | 84/16 | 0 | 68 | 0 | 141 | 0 | 0 | 0 | 366 | 2382 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 123.047945 | 123.047945 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 835 | 0 | 0 | 0 | completed |
| legacy-shorikov | 16.819145 | 16.819145 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 865 | 0 | completed |
| legacy-goranov | 33.0285 | 33.0285 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1746 | 0 | completed |
| legacy-bulaev | 1.119568 | 1.119568 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 99 | 452 | completed |
## d8-crosspolytope-vertices-last-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 46.792406 | 46.792406 | 0 | 88/16 | 0 | 71 | 1 | 72 | 0 | 0 | 0 | 96 | 811 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 48.465262 | 48.465262 | 0 | 88/16 | 0 | 71 | 1 | 72 | 0 | 0 | 0 | 96 | 811 | 9 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 50.510655 | 50.510655 | 0 | 87/16 | 0 | 70 | 1 | 71 | 0 | 0 | 0 | 96 | 752 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 90.935075 | 90.935075 | 0 | 84/16 | 0 | 67 | 1 | 140 | 0 | 0 | 0 | 184 | 1530 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 48.381311 | 48.381311 | 0 | 88/16 | 0 | 71 | 1 | 73 | 0 | 0 | 0 | 97 | 811 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 45.566818 | 45.566818 | 0 | 88/16 | 0 | 71 | 1 | 73 | 0 | 0 | 0 | 97 | 811 | 7 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 25.805228 | 25.805228 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 373 | 0 | 0 | 0 | 0 | 0 | complete |
| a44-paper | 30.118951 | 30.118951 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 373 | 0 | 0 | 0 | 0 | 0 | complete |
| grouped | 29.7212 | 29.7212 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 112 | 375 | 0 | 0 | 0 | 0 | 0 | complete |
| recursive | 141.993501 | 141.993501 | 0 | 84/16 | 0 | 68 | 0 | 141 | 0 | 0 | 0 | 366 | 2382 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 156.585035 | 156.585035 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 896 | 0 | 0 | 0 | completed |
| legacy-shorikov | 10.399337 | 10.399337 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 848 | 0 | completed |
| legacy-goranov | 28.857185 | 28.857185 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1750 | 0 | completed |
| legacy-bulaev | 1.703656 | 1.703656 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 99 | 452 | completed |
## d8-sphere-shuffled-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 53.732956 | 53.732956 | 0 | 91/32 | 0 | 49 | 10 | 59 | 0 | 0 | 0 | 96 | 823 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.113909 | 2.113909 | 0 | 95/32 | 0 | 50 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | complete |
| ordered | 73.527441 | 73.527441 | 0 | 90/32 | 0 | 50 | 8 | 58 | 0 | 0 | 0 | 96 | 850 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 69.638638 | 69.638638 | 0 | 88/32 | 0 | 49 | 7 | 56 | 0 | 0 | 0 | 95 | 810 | 20 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 70.124249 | 70.124249 | 0 | 91/32 | 0 | 50 | 9 | 74 | 0 | 0 | 0 | 115 | 832 | 374 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 76.300448 | 76.300448 | 0 | 91/32 | 0 | 50 | 9 | 74 | 0 | 0 | 0 | 115 | 832 | 377 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 89.359578 | 89.359578 | 0 | 83/32 | 0 | 44 | 7 | 103 | 0 | 0 | 0 | 171 | 1472 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 96.619167 | 96.619167 | 0 | 83/32 | 0 | 44 | 7 | 103 | 0 | 0 | 0 | 171 | 1472 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 91.090124 | 91.090124 | 0 | 83/32 | 0 | 46 | 5 | 104 | 0 | 0 | 0 | 179 | 1427 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 131.681537 | 131.681537 | 0 | 79/32 | 0 | 45 | 2 | 106 | 0 | 0 | 0 | 346 | 2180 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 174.502934 | 174.502934 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1002 | 0 | 0 | 0 | completed |
| legacy-shorikov | 16.4281 | 16.4281 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 953 | 0 | completed |
| legacy-goranov | 23.184896 | 23.184896 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 2.871624 | 2.871624 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-sphere-vertices-first-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 48.029377 | 48.029377 | 0 | 88/32 | 0 | 50 | 6 | 56 | 0 | 0 | 0 | 96 | 830 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 2.597494 | 2.597494 | 0 | 95/32 | 0 | 50 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 0 | 0 | complete |
| ordered | 51.779335 | 51.779335 | 0 | 89/32 | 0 | 49 | 8 | 57 | 0 | 0 | 0 | 96 | 861 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 50.883122 | 50.883122 | 0 | 89/32 | 0 | 49 | 8 | 57 | 0 | 0 | 0 | 95 | 822 | 14 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 52.808597 | 52.808597 | 0 | 88/32 | 0 | 50 | 6 | 58 | 0 | 0 | 0 | 99 | 830 | 45 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 58.235811 | 58.235811 | 0 | 88/32 | 0 | 50 | 6 | 58 | 0 | 0 | 0 | 99 | 830 | 45 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 77.075974 | 77.075974 | 0 | 79/32 | 0 | 42 | 5 | 95 | 0 | 0 | 0 | 167 | 1405 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 98.1742 | 98.1742 | 0 | 79/32 | 0 | 42 | 5 | 95 | 0 | 0 | 0 | 167 | 1405 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 120.848271 | 120.848271 | 0 | 85/32 | 0 | 46 | 7 | 108 | 0 | 0 | 0 | 181 | 1470 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 140.968919 | 140.968919 | 0 | 79/32 | 0 | 45 | 2 | 106 | 0 | 0 | 0 | 346 | 2180 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 154.325505 | 154.325505 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 992 | 0 | 0 | 0 | completed |
| legacy-shorikov | 19.728903 | 19.728903 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 960 | 0 | completed |
| legacy-goranov | 23.466638 | 23.466638 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1385 | 0 | completed |
| legacy-bulaev | 2.15735 | 2.15735 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-sphere-vertices-last-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 47.391929 | 47.391929 | 0 | 92/32 | 0 | 50 | 10 | 60 | 0 | 0 | 0 | 96 | 855 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 1.765745 | 1.765745 | 0 | 96/32 | 0 | 50 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 0 | 0 | 0 | complete |
| ordered | 50.495289 | 50.495289 | 0 | 89/32 | 0 | 49 | 8 | 57 | 0 | 0 | 0 | 96 | 861 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 51.870968 | 51.870968 | 0 | 92/32 | 0 | 50 | 10 | 60 | 0 | 0 | 0 | 96 | 855 | 16 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 54.9913 | 54.9913 | 0 | 86/32 | 0 | 49 | 5 | 55 | 0 | 0 | 0 | 95 | 823 | 23 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 48.483491 | 48.483491 | 0 | 86/32 | 0 | 49 | 5 | 55 | 0 | 0 | 0 | 95 | 823 | 23 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 71.540086 | 71.540086 | 0 | 79/32 | 0 | 42 | 5 | 95 | 0 | 0 | 0 | 167 | 1404 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 77.284383 | 77.284383 | 0 | 79/32 | 0 | 42 | 5 | 95 | 0 | 0 | 0 | 167 | 1404 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 93.999394 | 93.999394 | 0 | 88/32 | 0 | 49 | 7 | 113 | 0 | 0 | 0 | 184 | 1484 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 150.698471 | 150.698471 | 0 | 79/32 | 0 | 45 | 2 | 106 | 0 | 0 | 0 | 346 | 2180 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 180.833625 | 180.833625 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1003 | 0 | 0 | 0 | completed |
| legacy-shorikov | 18.570574 | 18.570574 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 947 | 0 | completed |
| legacy-goranov | 19.958823 | 19.958823 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 3.453828 | 3.453828 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
## d8-affine-slice-shuffled-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 52.087967 | 52.087967 | 0 | 92/64 | 0 | 28 | 0 | 28 | 0 | 0 | 0 | 96 | 1096 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 52.429704 | 52.429704 | 0 | 92/64 | 0 | 28 | 0 | 28 | 0 | 0 | 0 | 96 | 1096 | 3 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 52.499197 | 52.499197 | 0 | 91/64 | 0 | 27 | 0 | 27 | 0 | 0 | 0 | 96 | 1048 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 108.549023 | 108.549023 | 0 | 91/64 | 0 | 27 | 0 | 55 | 0 | 0 | 0 | 188 | 2148 | 3 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 57.722472 | 57.722472 | 0 | 92/64 | 0 | 28 | 0 | 29 | 0 | 0 | 0 | 97 | 1096 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 115.903596 | 115.903596 | 0 | 92/64 | 0 | 28 | 0 | 29 | 0 | 0 | 0 | 97 | 1096 | 8 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 95.161774 | 95.161774 | 0 | 85/64 | 0 | 21 | 0 | 45 | 0 | 0 | 0 | 176 | 1800 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 98.648637 | 98.648637 | 0 | 85/64 | 0 | 21 | 0 | 45 | 0 | 0 | 0 | 176 | 1800 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 102.892377 | 102.892377 | 0 | 86/64 | 0 | 22 | 0 | 38 | 0 | 0 | 0 | 184 | 1751 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 165.740765 | 165.740765 | 0 | 85/64 | 0 | 21 | 0 | 34 | 0 | 0 | 0 | 367 | 2711 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 216.387332 | 216.387332 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1061 | 0 | 0 | 0 | completed |
| legacy-shorikov | 21.177915 | 21.177915 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 991 | 0 | completed |
| legacy-goranov | 29.856695 | 29.856695 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 161 | 1546 | 0 | completed |
| legacy-bulaev | 14.175275 | 14.175275 | 0 | 67/64 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 518 | 1923 | completed |
## d8-affine-slice-vertices-first-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 52.270394 | 52.270394 | 0 | 88/64 | 0 | 24 | 0 | 24 | 0 | 0 | 0 | 96 | 1022 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 57.738535 | 57.738535 | 0 | 88/64 | 0 | 24 | 0 | 24 | 0 | 0 | 0 | 96 | 1022 | 21 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 56.291618 | 56.291618 | 0 | 89/64 | 0 | 25 | 0 | 26 | 0 | 0 | 0 | 96 | 1093 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 100.882604 | 100.882604 | 0 | 87/64 | 0 | 23 | 0 | 47 | 0 | 0 | 0 | 184 | 1990 | 21 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 60.044858 | 60.044858 | 0 | 86/64 | 0 | 22 | 0 | 23 | 0 | 0 | 0 | 101 | 975 | 77 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 56.412235 | 56.412235 | 0 | 88/64 | 0 | 24 | 0 | 25 | 0 | 0 | 0 | 97 | 1022 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 93.909227 | 93.909227 | 0 | 87/64 | 0 | 23 | 0 | 47 | 0 | 0 | 0 | 176 | 1732 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 84.238553 | 84.238553 | 0 | 87/64 | 0 | 23 | 0 | 47 | 0 | 0 | 0 | 176 | 1732 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 82.487892 | 82.487892 | 0 | 81/64 | 0 | 17 | 0 | 36 | 0 | 0 | 0 | 177 | 1518 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 171.45894 | 171.45894 | 0 | 85/64 | 0 | 21 | 0 | 34 | 0 | 0 | 0 | 367 | 2711 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 144.90731 | 144.90731 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 737 | 0 | 0 | 0 | completed |
| legacy-shorikov | 18.188957 | 18.188957 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 971 | 0 | completed |
| legacy-goranov | 20.434517 | 20.434517 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1512 | 0 | completed |
| legacy-bulaev | 17.232121 | 17.232121 | 0 | 66/64 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 83 | 691 | 2079 | completed |
## d8-affine-slice-vertices-last-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 63.374367 | 63.374367 | 0 | 93/64 | 0 | 29 | 0 | 29 | 0 | 0 | 0 | 96 | 1115 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 0.784186 | 0.784186 | 0 | 95/64 | 0 | 30 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 57.847698 | 57.847698 | 0 | 93/64 | 0 | 28 | 1 | 29 | 0 | 0 | 0 | 96 | 1069 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 57.301953 | 57.301953 | 0 | 92/64 | 0 | 28 | 0 | 28 | 0 | 0 | 0 | 95 | 1052 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 50.051653 | 50.051653 | 0 | 93/64 | 0 | 29 | 0 | 30 | 0 | 0 | 0 | 97 | 1115 | 4 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 52.243226 | 52.243226 | 0 | 93/64 | 0 | 29 | 0 | 30 | 0 | 0 | 0 | 97 | 1115 | 2 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 97.101148 | 97.101148 | 0 | 82/64 | 0 | 18 | 0 | 38 | 0 | 0 | 0 | 172 | 1665 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 91.863415 | 91.863415 | 0 | 82/64 | 0 | 18 | 0 | 38 | 0 | 0 | 0 | 172 | 1665 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 112.176826 | 112.176826 | 0 | 91/64 | 0 | 27 | 0 | 28 | 0 | 0 | 0 | 188 | 1916 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 192.291766 | 192.291766 | 0 | 85/64 | 0 | 21 | 0 | 34 | 0 | 0 | 0 | 367 | 2711 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 327.576941 | 327.576941 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1163 | 0 | 0 | 0 | completed |
| legacy-shorikov | 34.770848 | 34.770848 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 969 | 0 | completed |
| legacy-goranov | 59.961886 | 59.961886 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1826 | 0 | completed |
| legacy-bulaev | 11.257695 | 11.257695 | 0 | 67/64 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 341 | 1968 | completed |
## d8-ill-conditioned-simplex-shuffled-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 61.063714 | 61.063714 | 0 | 91/9 | 0 | 82 | 0 | 86 | 0 | 0 | 0 | 96 | 1309 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 3.180466 | 3.180466 | 0 | 96/9 | 0 | 85 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 0 | 0 | 0 | 0 | complete |
| ordered | 52.489139 | 52.489139 | 0 | 93/9 | 0 | 82 | 2 | 87 | 0 | 0 | 0 | 96 | 1257 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 61.397699 | 61.397699 | 0 | 91/9 | 0 | 82 | 0 | 86 | 0 | 0 | 0 | 96 | 1309 | 35 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 61.720369 | 61.720369 | 0 | 91/9 | 0 | 82 | 0 | 87 | 0 | 0 | 0 | 97 | 1309 | 33 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 58.582436 | 58.582436 | 0 | 91/9 | 0 | 82 | 0 | 87 | 0 | 0 | 0 | 97 | 1309 | 33 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 61.8435 | 61.8435 | 0 | 45/9 | 0 | 36 | 0 | 76 | 0 | 0 | 0 | 133 | 1259 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 65.193543 | 65.193543 | 0 | 45/9 | 0 | 36 | 0 | 76 | 0 | 0 | 0 | 133 | 1259 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 109.55761 | 109.55761 | 0 | 89/9 | 0 | 79 | 1 | 99 | 0 | 0 | 0 | 186 | 2301 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 192.983272 | 192.983272 | 0 | 86/9 | 0 | 77 | 0 | 159 | 0 | 0 | 0 | 360 | 2934 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 101.797255 | 101.797255 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 601 | 0 | 0 | 0 | completed |
| legacy-shorikov | 10.331241 | 10.331241 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 605 | 0 | completed |
| legacy-goranov | 20.260122 | 20.260122 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 1077 | 0 | completed |
| legacy-bulaev | 0.677677 | 0.677677 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 36 | 244 | completed |
## d8-ill-conditioned-simplex-vertices-first-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 55.81788 | 55.81788 | 0 | 88/9 | 0 | 79 | 0 | 81 | 0 | 0 | 0 | 96 | 1267 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 4.236547 | 4.236547 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | complete |
| ordered | 57.57762 | 57.57762 | 0 | 88/9 | 0 | 78 | 1 | 82 | 0 | 0 | 0 | 96 | 1271 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 8.399899 | 8.399899 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 8 | 9 | 0 | 0 | 0 | 0 | complete |
| a43-order | 58.633142 | 58.633142 | 0 | 88/9 | 0 | 79 | 0 | 82 | 0 | 0 | 0 | 97 | 1267 | 33 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 59.600384 | 59.600384 | 0 | 88/9 | 0 | 79 | 0 | 82 | 0 | 0 | 0 | 97 | 1267 | 9 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 61.791118 | 61.791118 | 0 | 47/9 | 0 | 38 | 0 | 80 | 0 | 0 | 0 | 134 | 1286 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 67.179221 | 67.179221 | 0 | 47/9 | 0 | 38 | 0 | 80 | 0 | 0 | 0 | 134 | 1286 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 92.110866 | 92.110866 | 0 | 85/9 | 0 | 75 | 1 | 94 | 0 | 0 | 0 | 180 | 2053 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 190.457785 | 190.457785 | 0 | 86/9 | 0 | 77 | 0 | 159 | 0 | 0 | 0 | 360 | 2934 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 94.626645 | 94.626645 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 587 | 0 | 0 | 0 | completed |
| legacy-shorikov | 10.84849 | 10.84849 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 596 | 0 | completed |
| legacy-goranov | 15.401352 | 15.401352 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1041 | 0 | completed |
| legacy-bulaev | 0.359966 | 0.359966 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
## d8-ill-conditioned-simplex-vertices-last-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 66.427301 | 66.427301 | 0 | 92/9 | 0 | 82 | 1 | 86 | 0 | 0 | 0 | 96 | 1301 | 0 | 0 | 0 | 0 | 0 | incomplete |
| basis | 80.502004 | 80.502004 | 0 | 92/9 | 0 | 82 | 1 | 86 | 0 | 0 | 0 | 96 | 1301 | 16 | 0 | 0 | 0 | 0 | incomplete |
| ordered | 99.698502 | 99.698502 | 0 | 88/9 | 0 | 78 | 1 | 82 | 0 | 0 | 0 | 96 | 1271 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a43 | 186.879987 | 186.879987 | 0 | 91/9 | 0 | 81 | 1 | 170 | 0 | 0 | 0 | 188 | 2586 | 16 | 0 | 0 | 0 | 0 | incomplete |
| a43-order | 73.230263 | 73.230263 | 0 | 92/9 | 0 | 82 | 1 | 88 | 0 | 0 | 0 | 98 | 1301 | 34 | 0 | 0 | 0 | 0 | incomplete |
| a43-tie | 68.772457 | 68.772457 | 0 | 92/9 | 0 | 82 | 1 | 87 | 0 | 0 | 0 | 97 | 1301 | 6 | 0 | 0 | 0 | 0 | incomplete |
| a44 | 57.782397 | 57.782397 | 0 | 47/9 | 0 | 38 | 0 | 80 | 0 | 0 | 0 | 134 | 1286 | 0 | 0 | 0 | 0 | 0 | incomplete |
| a44-paper | 62.302223 | 62.302223 | 0 | 47/9 | 0 | 38 | 0 | 80 | 0 | 0 | 0 | 134 | 1286 | 0 | 0 | 0 | 0 | 0 | incomplete |
| grouped | 117.509613 | 117.509613 | 0 | 89/9 | 0 | 80 | 0 | 100 | 0 | 0 | 0 | 189 | 2349 | 0 | 0 | 0 | 0 | 0 | incomplete |
| recursive | 190.448007 | 190.448007 | 0 | 86/9 | 0 | 77 | 0 | 159 | 0 | 0 | 0 | 360 | 2934 | 0 | 0 | 0 | 0 | 0 | incomplete |
| btulshor | 105.035131 | 105.035131 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 619 | 0 | 0 | 0 | completed |
| legacy-shorikov | 12.319084 | 12.319084 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 607 | 0 | completed |
| legacy-goranov | 16.069671 | 16.069671 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1056 | 0 | completed |
| legacy-bulaev | 0.943426 | 0.943426 | 0 | 14/9 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 77 | 438 | completed |

## Files

- `datasets.csv` and `datasets/*.csv`: generated point sets and ground-truth labels.
- `raw_results.csv`: every measured repetition.
- `summary.csv`: median timing and quality/work aggregates.
