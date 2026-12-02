# Hull reducer benchmark

Deterministic finite-binary64 point-cloud benchmark. Timing excludes dataset generation, registration, and workspace creation; it includes reduction, LP/phase-I work, and exact certificate checks performed by the reducer.

- Dimensions: 3 4 5 6 8
- Target points: 96
- Repetitions: 3
- Warmups: 0
- Per-run timeout: 60000 ms
- Master seed: 20261129

Quality is measured against constructed ground truth: `missing` counts true extreme coordinates absent from the output, `extra` counts retained non-extreme coordinates, and `dups` counts repeated retained coordinates. `minimal` requires the exact unique extreme coordinate set. BTULSHOR has no exact deletion certificates; its quality is therefore reported independently. The two A44 provider IDs share one implementation.

## Aggregate

`finished` counts complete reducer phases and completed BTULSHOR runs; it does not imply minimality. Times are medians of per-dataset median runtimes. Work columns are totals.

| algorithm | datasets | finished | minimal | lost vertices | median ms | mean retained | mean extra | HiGHS pivots | phase-I pivots | BTULSHOR pivots |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lp | 90 | 0 | 0 | 0 | 25.865167 | 91.11111111 | 59.3 | 79877 | 0 | 0 |
| basis | 90 | 79 | 10 | 0 | 0.9748655 | 85.64444444 | 51.1 | 14314 | 1062 | 0 |
| ordered | 90 | 0 | 0 | 0 | 25.82196 | 91.5 | 58.93333333 | 79215 | 0 | 0 |
| a43 | 90 | 10 | 10 | 0 | 25.8200145 | 77.86666667 | 47.77777778 | 82183 | 1062 | 0 |
| a43-order | 90 | 1 | 1 | 0 | 28.159551 | 86.68888889 | 56.16666667 | 77170 | 21910 | 0 |
| a43-tie | 90 | 0 | 1 | 0 | 28.4720125 | 86.24444444 | 55.93333333 | 76694 | 14036 | 0 |
| a44 | 90 | 53 | 53 | 0 | 17.691129 | 41.84444444 | 15.33333333 | 89840 | 0 | 0 |
| a44-paper | 90 | 53 | 53 | 0 | 17.7779495 | 41.84444444 | 15.33333333 | 89840 | 0 | 0 |
| grouped | 90 | 27 | 27 | 0 | 43.016301 | 64.87777778 | 36.82222222 | 117932 | 0 | 0 |
| recursive | 90 | 0 | 0 | 0 | 78.766074 | 75.53333333 | 49.36666667 | 215208 | 0 | 0 |
| btulshor | 90 | 90 | 90 | 0 | 80.7705845 | 24.86666667 | 0 | 0 | 0 | 62220 |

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

## d3-simplex-shuffled-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 22.753967 | 79/4 | 0 | 64 | 11 | 75 | 96 | 544 | 0 | 0 | incomplete |
| basis | 0.815625 | 94/4 | 0 | 70 | 20 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 22.51706 | 82/4 | 0 | 65 | 13 | 78 | 96 | 563 | 0 | 0 | incomplete |
| a43 | 22.652206 | 79/4 | 0 | 64 | 11 | 76 | 94 | 523 | 5 | 0 | incomplete |
| a43-order | 21.101764 | 67/4 | 0 | 58 | 5 | 66 | 89 | 485 | 46 | 0 | incomplete |
| a43-tie | 23.153748 | 79/4 | 0 | 64 | 11 | 77 | 98 | 544 | 13 | 0 | incomplete |
| a44 | 15.037657 | 4/4 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | complete |
| a44-paper | 14.872828 | 4/4 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | complete |
| grouped | 36.572656 | 72/4 | 0 | 62 | 6 | 124 | 171 | 921 | 0 | 0 | incomplete |
| recursive | 49.412429 | 43/4 | 0 | 38 | 1 | 110 | 259 | 1023 | 0 | 0 | incomplete |
| btulshor | 54.216501 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 384 | completed |
## d3-simplex-vertices-first-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 22.69006 | 81/4 | 0 | 63 | 14 | 78 | 96 | 571 | 0 | 0 | incomplete |
| basis | 0.524381 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 22.277429 | 82/4 | 0 | 67 | 11 | 78 | 96 | 540 | 0 | 0 | incomplete |
| a43 | 1.314582 | 4/4 | 0 | 0 | 0 | 0 | 4 | 6 | 4 | 0 | complete |
| a43-order | 22.996182 | 81/4 | 0 | 63 | 14 | 79 | 97 | 571 | 9 | 0 | incomplete |
| a43-tie | 23.203894 | 77/4 | 0 | 62 | 11 | 74 | 96 | 505 | 50 | 0 | incomplete |
| a44 | 15.085639 | 4/4 | 0 | 0 | 0 | 0 | 96 | 350 | 0 | 0 | complete |
| a44-paper | 15.072718 | 4/4 | 0 | 0 | 0 | 0 | 96 | 350 | 0 | 0 | complete |
| grouped | 15.279733 | 4/4 | 0 | 0 | 0 | 0 | 99 | 351 | 0 | 0 | complete |
| recursive | 49.461459 | 43/4 | 0 | 38 | 1 | 110 | 259 | 1023 | 0 | 0 | incomplete |
| btulshor | 75.912764 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | completed |
## d3-simplex-vertices-last-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.065954 | 84/4 | 0 | 68 | 12 | 81 | 96 | 576 | 0 | 0 | incomplete |
| basis | 0.480519 | 92/4 | 0 | 68 | 20 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 22.34343 | 78/4 | 0 | 64 | 10 | 74 | 96 | 546 | 0 | 0 | incomplete |
| a43 | 22.038844 | 77/4 | 0 | 64 | 9 | 74 | 92 | 549 | 7 | 0 | incomplete |
| a43-order | 23.449461 | 84/4 | 0 | 68 | 12 | 83 | 98 | 576 | 10 | 0 | incomplete |
| a43-tie | 23.131607 | 66/4 | 0 | 57 | 5 | 73 | 96 | 430 | 141 | 0 | incomplete |
| a44 | 16.154933 | 4/4 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | complete |
| a44-paper | 15.018799 | 4/4 | 0 | 0 | 0 | 0 | 97 | 305 | 0 | 0 | complete |
| grouped | 36.898403 | 68/4 | 0 | 59 | 5 | 119 | 173 | 875 | 0 | 0 | incomplete |
| recursive | 49.809205 | 43/4 | 0 | 38 | 1 | 110 | 259 | 1023 | 0 | 0 | incomplete |
| btulshor | 81.028265 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 383 | completed |
## d3-cube-shuffled-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 20.82742 | 75/8 | 0 | 57 | 10 | 67 | 96 | 511 | 0 | 0 | incomplete |
| basis | 0.427718 | 92/8 | 0 | 63 | 21 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 20.492384 | 78/8 | 0 | 59 | 11 | 70 | 96 | 509 | 0 | 0 | incomplete |
| a43 | 19.990702 | 71/8 | 0 | 53 | 10 | 63 | 92 | 477 | 6 | 0 | incomplete |
| a43-order | 23.435492 | 63/8 | 0 | 46 | 9 | 67 | 97 | 407 | 205 | 0 | incomplete |
| a43-tie | 21.827988 | 75/8 | 0 | 57 | 10 | 70 | 99 | 511 | 27 | 0 | incomplete |
| a44 | 16.207315 | 8/8 | 0 | 0 | 0 | 0 | 100 | 389 | 0 | 0 | complete |
| a44-paper | 16.236998 | 8/8 | 0 | 0 | 0 | 0 | 100 | 389 | 0 | 0 | complete |
| grouped | 33.597348 | 61/8 | 0 | 46 | 7 | 100 | 167 | 833 | 0 | 0 | incomplete |
| recursive | 40.829927 | 23/8 | 0 | 15 | 0 | 54 | 226 | 868 | 0 | 0 | incomplete |
| btulshor | 91.369896 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 506 | completed |
## d3-cube-vertices-first-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 21.211975 | 80/8 | 0 | 59 | 13 | 72 | 96 | 538 | 0 | 0 | incomplete |
| basis | 0.38672 | 65/8 | 0 | 42 | 15 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 20.757507 | 75/8 | 0 | 57 | 10 | 67 | 96 | 483 | 0 | 0 | incomplete |
| a43 | 13.784326 | 52/8 | 0 | 38 | 6 | 44 | 65 | 355 | 5 | 0 | incomplete |
| a43-order | 10.204531 | 10/8 | 0 | 2 | 0 | 5 | 43 | 64 | 191 | 0 | incomplete |
| a43-tie | 9.499536 | 9/8 | 0 | 1 | 0 | 5 | 38 | 54 | 192 | 0 | incomplete |
| a44 | 16.141662 | 8/8 | 0 | 0 | 0 | 0 | 100 | 363 | 0 | 0 | complete |
| a44-paper | 16.483823 | 8/8 | 0 | 0 | 0 | 0 | 100 | 363 | 0 | 0 | complete |
| grouped | 16.460355 | 8/8 | 0 | 0 | 0 | 0 | 103 | 366 | 0 | 0 | complete |
| recursive | 41.634865 | 23/8 | 0 | 15 | 0 | 54 | 226 | 868 | 0 | 0 | incomplete |
| btulshor | 65.296367 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 381 | completed |
## d3-cube-vertices-last-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 20.908367 | 71/8 | 0 | 55 | 8 | 63 | 96 | 486 | 0 | 0 | incomplete |
| basis | 0.431559 | 89/8 | 0 | 63 | 18 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 20.888322 | 76/8 | 0 | 58 | 10 | 69 | 96 | 525 | 0 | 0 | incomplete |
| a43 | 19.789484 | 73/8 | 0 | 55 | 10 | 65 | 89 | 481 | 6 | 0 | incomplete |
| a43-order | 21.172513 | 79/8 | 0 | 59 | 12 | 73 | 94 | 492 | 26 | 0 | incomplete |
| a43-tie | 21.065374 | 69/8 | 0 | 50 | 11 | 62 | 95 | 489 | 26 | 0 | incomplete |
| a44 | 16.709275 | 8/8 | 0 | 0 | 0 | 0 | 101 | 392 | 0 | 0 | complete |
| a44-paper | 16.456723 | 8/8 | 0 | 0 | 0 | 0 | 101 | 392 | 0 | 0 | complete |
| grouped | 36.616375 | 65/8 | 0 | 49 | 8 | 98 | 176 | 901 | 0 | 0 | incomplete |
| recursive | 41.595331 | 23/8 | 0 | 15 | 0 | 54 | 226 | 868 | 0 | 0 | incomplete |
| btulshor | 73.949616 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 560 | completed |
## d3-crosspolytope-shuffled-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.526426 | 91/6 | 0 | 80 | 5 | 85 | 96 | 520 | 0 | 0 | incomplete |
| basis | 0.890636 | 96/6 | 0 | 83 | 7 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 24.132802 | 94/6 | 0 | 83 | 5 | 88 | 96 | 549 | 0 | 0 | incomplete |
| a43 | 24.259776 | 91/6 | 0 | 80 | 5 | 85 | 96 | 520 | 6 | 0 | incomplete |
| a43-order | 25.735486 | 91/6 | 0 | 80 | 5 | 92 | 103 | 506 | 60 | 0 | incomplete |
| a43-tie | 27.554054 | 90/6 | 0 | 79 | 5 | 97 | 108 | 498 | 128 | 0 | incomplete |
| a44 | 15.867249 | 6/6 | 0 | 0 | 0 | 0 | 99 | 363 | 0 | 0 | complete |
| a44-paper | 15.865294 | 6/6 | 0 | 0 | 0 | 0 | 99 | 363 | 0 | 0 | complete |
| grouped | 16.301811 | 6/6 | 0 | 0 | 0 | 0 | 101 | 367 | 0 | 0 | complete |
| recursive | 74.111301 | 83/6 | 0 | 76 | 1 | 225 | 349 | 1660 | 0 | 0 | incomplete |
| btulshor | 53.736952 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 389 | completed |
## d3-crosspolytope-vertices-first-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.828007 | 91/6 | 0 | 81 | 4 | 85 | 96 | 563 | 0 | 0 | incomplete |
| basis | 0.457122 | 52/6 | 0 | 46 | 0 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 23.23539 | 93/6 | 0 | 82 | 5 | 87 | 96 | 506 | 0 | 0 | incomplete |
| a43 | 11.939007 | 52/6 | 0 | 46 | 0 | 46 | 52 | 288 | 4 | 0 | incomplete |
| a43-order | 11.227378 | 22/6 | 0 | 16 | 0 | 32 | 52 | 88 | 168 | 0 | incomplete |
| a43-tie | 9.721356 | 15/6 | 0 | 9 | 0 | 19 | 42 | 57 | 160 | 0 | incomplete |
| a44 | 15.422908 | 6/6 | 0 | 0 | 0 | 0 | 98 | 314 | 0 | 0 | complete |
| a44-paper | 15.723652 | 6/6 | 0 | 0 | 0 | 0 | 98 | 314 | 0 | 0 | complete |
| grouped | 15.808371 | 6/6 | 0 | 0 | 0 | 0 | 101 | 315 | 0 | 0 | complete |
| recursive | 74.291704 | 83/6 | 0 | 76 | 1 | 225 | 349 | 1660 | 0 | 0 | incomplete |
| btulshor | 51.096333 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 378 | completed |
## d3-crosspolytope-vertices-last-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.73728 | 92/6 | 0 | 81 | 5 | 87 | 96 | 564 | 0 | 0 | incomplete |
| basis | 0.741592 | 95/6 | 0 | 83 | 6 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 23.419984 | 92/6 | 0 | 81 | 5 | 86 | 96 | 554 | 0 | 0 | incomplete |
| a43 | 23.722403 | 90/6 | 0 | 79 | 5 | 84 | 95 | 517 | 5 | 0 | incomplete |
| a43-order | 25.330396 | 89/6 | 0 | 78 | 5 | 86 | 98 | 538 | 66 | 0 | incomplete |
| a43-tie | 25.136721 | 89/6 | 0 | 78 | 5 | 86 | 98 | 531 | 65 | 0 | incomplete |
| a44 | 15.698159 | 6/6 | 0 | 0 | 0 | 0 | 99 | 314 | 0 | 0 | complete |
| a44-paper | 15.632158 | 6/6 | 0 | 0 | 0 | 0 | 99 | 314 | 0 | 0 | complete |
| grouped | 15.921097 | 6/6 | 0 | 0 | 0 | 0 | 102 | 316 | 0 | 0 | complete |
| recursive | 74.139375 | 83/6 | 0 | 76 | 1 | 225 | 349 | 1660 | 0 | 0 | incomplete |
| btulshor | 54.982737 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 386 | completed |
## d3-sphere-shuffled-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 24.609686 | 88/32 | 0 | 46 | 10 | 57 | 96 | 494 | 0 | 0 | incomplete |
| basis | 1.20416 | 96/32 | 0 | 46 | 18 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 24.914761 | 93/32 | 0 | 46 | 15 | 61 | 96 | 485 | 0 | 0 | incomplete |
| a43 | 25.606554 | 88/32 | 0 | 46 | 10 | 57 | 96 | 494 | 7 | 0 | incomplete |
| a43-order | 56.114399 | 88/32 | 0 | 46 | 10 | 117 | 187 | 455 | 878 | 0 | incomplete |
| a43-tie | 55.769865 | 88/32 | 0 | 46 | 10 | 117 | 187 | 455 | 878 | 0 | incomplete |
| a44 | 42.584095 | 88/32 | 0 | 45 | 11 | 113 | 181 | 896 | 0 | 0 | incomplete |
| a44-paper | 42.83881 | 88/32 | 0 | 45 | 11 | 113 | 181 | 896 | 0 | 0 | incomplete |
| grouped | 43.150869 | 89/32 | 0 | 46 | 11 | 114 | 183 | 878 | 0 | 0 | incomplete |
| recursive | 77.307164 | 82/32 | 0 | 43 | 7 | 165 | 355 | 1623 | 0 | 0 | incomplete |
| btulshor | 67.648738 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | completed |
## d3-sphere-vertices-first-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.828843 | 91/32 | 0 | 46 | 13 | 60 | 96 | 474 | 0 | 0 | incomplete |
| basis | 0.88407 | 95/32 | 0 | 46 | 17 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 23.717024 | 93/32 | 0 | 45 | 16 | 61 | 96 | 480 | 0 | 0 | incomplete |
| a43 | 24.109332 | 92/32 | 0 | 46 | 14 | 60 | 95 | 489 | 4 | 0 | incomplete |
| a43-order | 28.161963 | 89/32 | 0 | 46 | 11 | 58 | 109 | 465 | 129 | 0 | incomplete |
| a43-tie | 28.164407 | 89/32 | 0 | 46 | 11 | 58 | 109 | 465 | 129 | 0 | incomplete |
| a44 | 41.639467 | 88/32 | 0 | 45 | 11 | 113 | 180 | 907 | 0 | 0 | incomplete |
| a44-paper | 42.000066 | 88/32 | 0 | 45 | 11 | 113 | 180 | 907 | 0 | 0 | incomplete |
| grouped | 42.501188 | 89/32 | 0 | 46 | 11 | 116 | 185 | 900 | 0 | 0 | incomplete |
| recursive | 75.382502 | 82/32 | 0 | 43 | 7 | 165 | 355 | 1623 | 0 | 0 | incomplete |
| btulshor | 59.128396 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | completed |
## d3-sphere-vertices-last-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.528309 | 90/32 | 0 | 46 | 12 | 58 | 96 | 478 | 0 | 0 | incomplete |
| basis | 0.900135 | 94/32 | 0 | 46 | 16 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 23.891282 | 93/32 | 0 | 45 | 16 | 61 | 96 | 480 | 0 | 0 | incomplete |
| a43 | 23.780511 | 90/32 | 0 | 46 | 12 | 59 | 94 | 467 | 6 | 0 | incomplete |
| a43-order | 66.151021 | 81/32 | 0 | 46 | 3 | 100 | 177 | 444 | 1237 | 0 | incomplete |
| a43-tie | 65.932204 | 81/32 | 0 | 46 | 3 | 100 | 177 | 444 | 1233 | 0 | incomplete |
| a44 | 41.768186 | 88/32 | 0 | 45 | 11 | 113 | 180 | 907 | 0 | 0 | incomplete |
| a44-paper | 41.848645 | 88/32 | 0 | 45 | 11 | 113 | 180 | 907 | 0 | 0 | incomplete |
| grouped | 42.736419 | 89/32 | 0 | 46 | 11 | 116 | 185 | 900 | 0 | 0 | incomplete |
| recursive | 75.787518 | 82/32 | 0 | 43 | 7 | 165 | 355 | 1623 | 0 | 0 | incomplete |
| btulshor | 74.824317 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 456 | completed |
## d3-affine-slice-shuffled-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 18.848908 | 55/4 | 0 | 20 | 31 | 51 | 96 | 300 | 0 | 0 | incomplete |
| basis | 0.295295 | 78/4 | 0 | 20 | 54 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 18.014286 | 56/4 | 0 | 19 | 33 | 52 | 96 | 267 | 0 | 0 | incomplete |
| a43 | 14.793553 | 44/4 | 0 | 18 | 22 | 41 | 78 | 250 | 4 | 0 | incomplete |
| a43-order | 13.273284 | 37/4 | 0 | 16 | 17 | 37 | 70 | 200 | 35 | 0 | incomplete |
| a43-tie | 10.830949 | 27/4 | 0 | 14 | 9 | 28 | 58 | 157 | 45 | 0 | incomplete |
| a44 | 14.893497 | 4/4 | 0 | 0 | 0 | 0 | 97 | 277 | 0 | 0 | complete |
| a44-paper | 15.106727 | 4/4 | 0 | 0 | 0 | 0 | 97 | 277 | 0 | 0 | complete |
| grouped | 21.446502 | 25/4 | 0 | 16 | 5 | 41 | 129 | 419 | 0 | 0 | incomplete |
| recursive | 30.614702 | 22/4 | 0 | 15 | 3 | 64 | 185 | 414 | 0 | 0 | incomplete |
| btulshor | 48.288225 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 343 | completed |
## d3-affine-slice-vertices-first-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 18.395207 | 53/4 | 0 | 20 | 29 | 49 | 96 | 310 | 0 | 0 | incomplete |
| basis | 0.370586 | 40/4 | 0 | 9 | 27 | 0 | 0 | 0 | 3 | 0 | complete |
| ordered | 18.679748 | 56/4 | 0 | 21 | 31 | 52 | 96 | 298 | 0 | 0 | incomplete |
| a43 | 7.191089 | 22/4 | 0 | 9 | 9 | 18 | 40 | 109 | 3 | 0 | incomplete |
| a43-order | 15.988563 | 47/4 | 0 | 19 | 24 | 44 | 84 | 237 | 22 | 0 | incomplete |
| a43-tie | 16.311377 | 47/4 | 0 | 19 | 24 | 44 | 84 | 237 | 27 | 0 | incomplete |
| a44 | 14.921853 | 4/4 | 0 | 0 | 0 | 0 | 97 | 278 | 0 | 0 | complete |
| a44-paper | 15.100232 | 4/4 | 0 | 0 | 0 | 0 | 97 | 278 | 0 | 0 | complete |
| grouped | 15.180691 | 4/4 | 0 | 0 | 0 | 0 | 99 | 295 | 0 | 0 | complete |
| recursive | 30.777017 | 22/4 | 0 | 15 | 3 | 64 | 185 | 414 | 0 | 0 | incomplete |
| btulshor | 41.797449 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 285 | completed |
## d3-affine-slice-vertices-last-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 18.60292 | 57/4 | 0 | 20 | 33 | 53 | 96 | 294 | 0 | 0 | incomplete |
| basis | 0.628446 | 80/4 | 0 | 21 | 55 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 18.431665 | 56/4 | 0 | 19 | 33 | 52 | 96 | 319 | 0 | 0 | incomplete |
| a43 | 15.302497 | 41/4 | 0 | 20 | 17 | 37 | 80 | 226 | 4 | 0 | incomplete |
| a43-order | 17.392194 | 51/4 | 0 | 18 | 29 | 48 | 92 | 277 | 4 | 0 | incomplete |
| a43-tie | 15.031785 | 49/4 | 0 | 19 | 26 | 48 | 81 | 231 | 15 | 0 | incomplete |
| a44 | 15.202552 | 4/4 | 0 | 0 | 0 | 0 | 97 | 280 | 0 | 0 | complete |
| a44-paper | 14.983105 | 4/4 | 0 | 0 | 0 | 0 | 97 | 280 | 0 | 0 | complete |
| grouped | 23.942475 | 33/4 | 0 | 15 | 14 | 59 | 140 | 409 | 0 | 0 | incomplete |
| recursive | 30.448895 | 22/4 | 0 | 15 | 3 | 64 | 185 | 414 | 0 | 0 | incomplete |
| btulshor | 49.784815 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 346 | completed |
## d3-ill-conditioned-simplex-shuffled-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 22.227903 | 74/4 | 0 | 53 | 17 | 70 | 96 | 473 | 0 | 0 | incomplete |
| basis | 0.785243 | 93/4 | 0 | 60 | 29 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 21.743822 | 70/4 | 0 | 48 | 18 | 66 | 96 | 415 | 0 | 0 | incomplete |
| a43 | 21.787405 | 66/4 | 0 | 51 | 11 | 62 | 93 | 410 | 7 | 0 | incomplete |
| a43-order | 21.361223 | 64/4 | 0 | 48 | 12 | 61 | 93 | 437 | 10 | 0 | incomplete |
| a43-tie | 32.67234 | 46/4 | 0 | 38 | 4 | 85 | 117 | 262 | 609 | 0 | incomplete |
| a44 | 16.746846 | 4/4 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | complete |
| a44-paper | 16.653956 | 4/4 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | complete |
| grouped | 33.518627 | 55/4 | 0 | 46 | 5 | 85 | 159 | 729 | 0 | 0 | incomplete |
| recursive | 50.049449 | 42/4 | 0 | 35 | 3 | 106 | 254 | 933 | 0 | 0 | incomplete |
| btulshor | 45.776185 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | completed |
## d3-ill-conditioned-simplex-vertices-first-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 22.103512 | 65/4 | 0 | 48 | 13 | 61 | 96 | 444 | 0 | 0 | incomplete |
| basis | 1.39078 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 21.674398 | 78/4 | 0 | 55 | 19 | 74 | 96 | 419 | 0 | 0 | incomplete |
| a43 | 2.112537 | 4/4 | 0 | 0 | 0 | 0 | 4 | 3 | 4 | 0 | complete |
| a43-order | 26.635335 | 65/4 | 0 | 48 | 13 | 78 | 113 | 432 | 150 | 0 | incomplete |
| a43-tie | 21.965642 | 65/4 | 0 | 48 | 13 | 62 | 97 | 444 | 6 | 0 | incomplete |
| a44 | 16.579642 | 4/4 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | complete |
| a44-paper | 16.64257 | 4/4 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | complete |
| grouped | 34.801709 | 55/4 | 0 | 42 | 9 | 92 | 163 | 867 | 0 | 0 | incomplete |
| recursive | 49.239759 | 42/4 | 0 | 35 | 3 | 106 | 254 | 933 | 0 | 0 | incomplete |
| btulshor | 44.892602 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 316 | completed |
## d3-ill-conditioned-simplex-vertices-last-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 21.861507 | 72/4 | 0 | 51 | 17 | 68 | 96 | 418 | 0 | 0 | incomplete |
| basis | 0.737331 | 93/4 | 0 | 60 | 29 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 21.676353 | 78/4 | 0 | 55 | 19 | 74 | 96 | 419 | 0 | 0 | incomplete |
| a43 | 21.595824 | 63/4 | 0 | 48 | 11 | 59 | 93 | 422 | 4 | 0 | incomplete |
| a43-order | 26.880762 | 33/4 | 0 | 25 | 4 | 63 | 102 | 190 | 526 | 0 | incomplete |
| a43-tie | 24.085023 | 23/4 | 0 | 19 | 0 | 43 | 83 | 128 | 530 | 0 | incomplete |
| a44 | 16.599477 | 4/4 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | complete |
| a44-paper | 16.587674 | 4/4 | 0 | 0 | 0 | 0 | 96 | 331 | 0 | 0 | complete |
| grouped | 34.070523 | 57/4 | 0 | 44 | 9 | 90 | 162 | 779 | 0 | 0 | incomplete |
| recursive | 49.145122 | 42/4 | 0 | 35 | 3 | 106 | 254 | 933 | 0 | 0 | incomplete |
| btulshor | 46.733099 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | completed |
## d4-simplex-shuffled-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.752939 | 87/5 | 0 | 77 | 5 | 82 | 96 | 789 | 0 | 0 | incomplete |
| basis | 0.399151 | 88/5 | 0 | 74 | 9 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 25.426493 | 90/5 | 0 | 80 | 5 | 85 | 96 | 733 | 0 | 0 | incomplete |
| a43 | 23.634886 | 82/5 | 0 | 72 | 5 | 77 | 88 | 711 | 5 | 0 | incomplete |
| a43-order | 26.248963 | 87/5 | 0 | 77 | 5 | 83 | 97 | 789 | 12 | 0 | incomplete |
| a43-tie | 26.950324 | 87/5 | 0 | 77 | 5 | 83 | 98 | 789 | 31 | 0 | incomplete |
| a44 | 15.8384 | 5/5 | 0 | 0 | 0 | 0 | 96 | 431 | 0 | 0 | complete |
| a44-paper | 15.830577 | 5/5 | 0 | 0 | 0 | 0 | 96 | 431 | 0 | 0 | complete |
| grouped | 44.257239 | 86/5 | 0 | 77 | 4 | 151 | 182 | 1288 | 0 | 0 | incomplete |
| recursive | 71.063549 | 70/5 | 0 | 64 | 1 | 150 | 325 | 1855 | 0 | 0 | incomplete |
| btulshor | 64.583251 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 487 | completed |
## d4-simplex-vertices-first-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.708518 | 87/5 | 0 | 78 | 4 | 82 | 96 | 786 | 0 | 0 | incomplete |
| basis | 0.63983 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 25.151313 | 89/5 | 0 | 79 | 5 | 85 | 96 | 715 | 0 | 0 | incomplete |
| a43 | 1.546111 | 5/5 | 0 | 0 | 0 | 0 | 5 | 6 | 5 | 0 | complete |
| a43-order | 28.157139 | 87/5 | 0 | 78 | 4 | 83 | 99 | 778 | 80 | 0 | incomplete |
| a43-tie | 26.224587 | 87/5 | 0 | 78 | 4 | 83 | 97 | 786 | 17 | 0 | incomplete |
| a44 | 15.982834 | 5/5 | 0 | 0 | 0 | 0 | 96 | 448 | 0 | 0 | complete |
| a44-paper | 15.977316 | 5/5 | 0 | 0 | 0 | 0 | 96 | 448 | 0 | 0 | complete |
| grouped | 16.482908 | 5/5 | 0 | 0 | 0 | 0 | 100 | 449 | 0 | 0 | complete |
| recursive | 71.265043 | 70/5 | 0 | 64 | 1 | 150 | 325 | 1855 | 0 | 0 | incomplete |
| btulshor | 61.916789 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 475 | completed |
## d4-simplex-vertices-last-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.859168 | 94/5 | 0 | 81 | 8 | 90 | 96 | 766 | 0 | 0 | incomplete |
| basis | 0.757934 | 94/5 | 0 | 81 | 8 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 25.13462 | 87/5 | 0 | 77 | 5 | 83 | 96 | 709 | 0 | 0 | incomplete |
| a43 | 25.667939 | 88/5 | 0 | 77 | 6 | 84 | 94 | 755 | 6 | 0 | incomplete |
| a43-order | 27.974009 | 87/5 | 0 | 78 | 4 | 84 | 97 | 768 | 80 | 0 | incomplete |
| a43-tie | 29.431978 | 87/5 | 0 | 78 | 4 | 87 | 100 | 768 | 125 | 0 | incomplete |
| a44 | 15.858583 | 5/5 | 0 | 0 | 0 | 0 | 97 | 389 | 0 | 0 | complete |
| a44-paper | 15.84692 | 5/5 | 0 | 0 | 0 | 0 | 97 | 389 | 0 | 0 | complete |
| grouped | 45.609045 | 86/5 | 0 | 77 | 4 | 128 | 186 | 1301 | 0 | 0 | incomplete |
| recursive | 71.108524 | 70/5 | 0 | 64 | 1 | 150 | 325 | 1855 | 0 | 0 | incomplete |
| btulshor | 66.738388 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 485 | completed |
## d4-cube-shuffled-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.695717 | 86/16 | 0 | 67 | 3 | 70 | 96 | 731 | 0 | 0 | incomplete |
| basis | 0.770785 | 95/16 | 0 | 74 | 5 | 0 | 0 | 0 | 8 | 0 | complete |
| ordered | 22.899928 | 83/16 | 0 | 63 | 4 | 67 | 96 | 667 | 0 | 0 | incomplete |
| a43 | 23.806208 | 82/16 | 0 | 63 | 3 | 67 | 95 | 691 | 8 | 0 | incomplete |
| a43-order | 24.714793 | 80/16 | 0 | 63 | 1 | 68 | 99 | 696 | 50 | 0 | incomplete |
| a43-tie | 24.509665 | 82/16 | 0 | 63 | 3 | 67 | 97 | 757 | 28 | 0 | incomplete |
| a44 | 19.578064 | 16/16 | 0 | 0 | 0 | 0 | 107 | 587 | 0 | 0 | complete |
| a44-paper | 19.639316 | 16/16 | 0 | 0 | 0 | 0 | 107 | 587 | 0 | 0 | complete |
| grouped | 39.048078 | 69/16 | 0 | 51 | 2 | 85 | 176 | 1131 | 0 | 0 | incomplete |
| recursive | 65.170065 | 53/16 | 0 | 37 | 0 | 96 | 315 | 1738 | 0 | 0 | incomplete |
| btulshor | 88.484301 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 666 | completed |
## d4-cube-vertices-first-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 22.961458 | 79/16 | 0 | 60 | 3 | 64 | 96 | 666 | 0 | 0 | incomplete |
| basis | 0.525079 | 89/16 | 0 | 67 | 6 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 22.968303 | 84/16 | 0 | 63 | 5 | 69 | 96 | 687 | 0 | 0 | incomplete |
| a43 | 22.237887 | 76/16 | 0 | 56 | 4 | 61 | 89 | 634 | 9 | 0 | incomplete |
| a43-order | 19.81888 | 16/16 | 0 | 0 | 0 | 0 | 63 | 91 | 438 | 0 | complete |
| a43-tie | 19.59273 | 16/16 | 0 | 0 | 0 | 2 | 62 | 103 | 411 | 0 | incomplete |
| a44 | 19.75246 | 16/16 | 0 | 0 | 0 | 0 | 107 | 579 | 0 | 0 | complete |
| a44-paper | 19.660756 | 16/16 | 0 | 0 | 0 | 0 | 107 | 579 | 0 | 0 | complete |
| grouped | 20.215587 | 16/16 | 0 | 0 | 0 | 0 | 111 | 582 | 0 | 0 | complete |
| recursive | 65.952024 | 53/16 | 0 | 37 | 0 | 96 | 315 | 1738 | 0 | 0 | incomplete |
| btulshor | 63.192603 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 481 | completed |
## d4-cube-vertices-last-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 24.208083 | 90/16 | 0 | 71 | 3 | 74 | 96 | 703 | 0 | 0 | incomplete |
| basis | 0.869333 | 95/16 | 0 | 74 | 5 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 22.83162 | 81/16 | 0 | 60 | 5 | 66 | 96 | 687 | 0 | 0 | incomplete |
| a43 | 24.704525 | 83/16 | 0 | 64 | 3 | 67 | 95 | 752 | 9 | 0 | incomplete |
| a43-order | 27.392776 | 83/16 | 0 | 65 | 2 | 73 | 101 | 713 | 110 | 0 | incomplete |
| a43-tie | 24.171555 | 90/16 | 0 | 71 | 3 | 75 | 97 | 703 | 9 | 0 | incomplete |
| a44 | 19.453113 | 16/16 | 0 | 0 | 0 | 0 | 108 | 546 | 0 | 0 | complete |
| a44-paper | 19.74345 | 16/16 | 0 | 0 | 0 | 0 | 108 | 546 | 0 | 0 | complete |
| grouped | 43.266444 | 73/16 | 0 | 55 | 2 | 79 | 188 | 1262 | 0 | 0 | incomplete |
| recursive | 65.924715 | 53/16 | 0 | 37 | 0 | 96 | 315 | 1738 | 0 | 0 | incomplete |
| btulshor | 114.803937 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 845 | completed |
## d4-crosspolytope-shuffled-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.241127 | 92/8 | 0 | 82 | 2 | 85 | 96 | 573 | 0 | 0 | incomplete |
| basis | 1.019217 | 96/8 | 0 | 85 | 3 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 24.895475 | 88/8 | 0 | 78 | 2 | 80 | 96 | 613 | 0 | 0 | incomplete |
| a43 | 25.782898 | 92/8 | 0 | 82 | 2 | 85 | 96 | 573 | 5 | 0 | incomplete |
| a43-order | 27.929238 | 88/8 | 0 | 78 | 2 | 85 | 101 | 610 | 67 | 0 | incomplete |
| a43-tie | 26.925387 | 92/8 | 0 | 82 | 2 | 88 | 99 | 573 | 37 | 0 | incomplete |
| a44 | 15.804035 | 8/8 | 0 | 0 | 0 | 0 | 99 | 312 | 0 | 0 | complete |
| a44-paper | 15.978781 | 8/8 | 0 | 0 | 0 | 0 | 99 | 312 | 0 | 0 | complete |
| grouped | 16.271073 | 8/8 | 0 | 0 | 0 | 0 | 103 | 314 | 0 | 0 | complete |
| recursive | 82.382266 | 86/8 | 0 | 76 | 2 | 202 | 363 | 2035 | 0 | 0 | incomplete |
| btulshor | 65.458232 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 485 | completed |
## d4-crosspolytope-vertices-first-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.137828 | 92/8 | 0 | 82 | 2 | 85 | 96 | 593 | 0 | 0 | incomplete |
| basis | 0.484081 | 57/8 | 0 | 49 | 0 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 25.067497 | 91/8 | 0 | 81 | 2 | 83 | 96 | 605 | 0 | 0 | incomplete |
| a43 | 14.204284 | 55/8 | 0 | 47 | 0 | 47 | 57 | 334 | 5 | 0 | incomplete |
| a43-order | 25.666539 | 91/8 | 0 | 81 | 2 | 84 | 97 | 596 | 29 | 0 | incomplete |
| a43-tie | 25.346031 | 92/8 | 0 | 82 | 2 | 86 | 97 | 593 | 10 | 0 | incomplete |
| a44 | 15.855997 | 8/8 | 0 | 0 | 0 | 0 | 99 | 313 | 0 | 0 | complete |
| a44-paper | 15.902861 | 8/8 | 0 | 0 | 0 | 0 | 99 | 313 | 0 | 0 | complete |
| grouped | 16.419769 | 8/8 | 0 | 0 | 0 | 0 | 103 | 314 | 0 | 0 | complete |
| recursive | 82.725402 | 86/8 | 0 | 76 | 2 | 202 | 363 | 2035 | 0 | 0 | incomplete |
| btulshor | 62.064638 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 472 | completed |
## d4-crosspolytope-vertices-last-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 24.94639 | 90/8 | 0 | 80 | 2 | 82 | 96 | 601 | 0 | 0 | incomplete |
| basis | 0.794811 | 95/8 | 0 | 85 | 2 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 29.245354 | 90/8 | 0 | 80 | 2 | 82 | 96 | 592 | 0 | 0 | incomplete |
| a43 | 26.192664 | 88/8 | 0 | 79 | 1 | 80 | 95 | 598 | 6 | 0 | incomplete |
| a43-order | 27.620322 | 90/8 | 0 | 80 | 2 | 85 | 99 | 601 | 38 | 0 | incomplete |
| a43-tie | 25.721993 | 90/8 | 0 | 80 | 2 | 84 | 98 | 601 | 21 | 0 | incomplete |
| a44 | 17.022581 | 8/8 | 0 | 0 | 0 | 0 | 100 | 436 | 0 | 0 | complete |
| a44-paper | 16.868648 | 8/8 | 0 | 0 | 0 | 0 | 100 | 436 | 0 | 0 | complete |
| grouped | 17.28547 | 8/8 | 0 | 0 | 0 | 0 | 104 | 438 | 0 | 0 | complete |
| recursive | 84.035582 | 86/8 | 0 | 76 | 2 | 202 | 363 | 2035 | 0 | 0 | incomplete |
| btulshor | 69.106049 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | completed |
## d4-sphere-shuffled-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 26.106548 | 89/32 | 0 | 47 | 10 | 58 | 96 | 688 | 0 | 0 | incomplete |
| basis | 1.486465 | 96/32 | 0 | 48 | 16 | 0 | 0 | 0 | 11 | 0 | complete |
| ordered | 26.205934 | 91/32 | 0 | 47 | 12 | 60 | 96 | 653 | 0 | 0 | incomplete |
| a43 | 27.600345 | 89/32 | 0 | 47 | 10 | 58 | 96 | 688 | 11 | 0 | incomplete |
| a43-order | 70.236384 | 89/32 | 0 | 48 | 9 | 117 | 187 | 644 | 1179 | 0 | incomplete |
| a43-tie | 70.303852 | 89/32 | 0 | 48 | 9 | 117 | 187 | 644 | 1179 | 0 | incomplete |
| a44 | 44.344881 | 85/32 | 0 | 45 | 8 | 109 | 179 | 1084 | 0 | 0 | incomplete |
| a44-paper | 44.019135 | 85/32 | 0 | 45 | 8 | 109 | 179 | 1084 | 0 | 0 | incomplete |
| grouped | 44.872056 | 86/32 | 0 | 45 | 9 | 110 | 182 | 1138 | 0 | 0 | incomplete |
| recursive | 77.35148 | 81/32 | 0 | 48 | 1 | 123 | 341 | 1988 | 0 | 0 | incomplete |
| btulshor | 80.627806 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | completed |
## d4-sphere-vertices-first-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.722133 | 85/32 | 0 | 46 | 7 | 53 | 96 | 664 | 0 | 0 | incomplete |
| basis | 0.897899 | 95/32 | 0 | 48 | 15 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 25.589849 | 91/32 | 0 | 47 | 12 | 60 | 96 | 642 | 0 | 0 | incomplete |
| a43 | 26.146356 | 90/32 | 0 | 48 | 10 | 58 | 95 | 661 | 6 | 0 | incomplete |
| a43-order | 30.652825 | 85/32 | 0 | 46 | 7 | 54 | 106 | 656 | 133 | 0 | incomplete |
| a43-tie | 30.843845 | 85/32 | 0 | 46 | 7 | 54 | 106 | 656 | 133 | 0 | incomplete |
| a44 | 44.416469 | 88/32 | 0 | 46 | 10 | 112 | 179 | 1095 | 0 | 0 | incomplete |
| a44-paper | 44.568028 | 88/32 | 0 | 46 | 10 | 112 | 179 | 1095 | 0 | 0 | incomplete |
| grouped | 44.401174 | 86/32 | 0 | 47 | 7 | 109 | 181 | 1102 | 0 | 0 | incomplete |
| recursive | 77.541311 | 81/32 | 0 | 48 | 1 | 123 | 341 | 1988 | 0 | 0 | incomplete |
| btulshor | 69.540956 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | completed |
## d4-sphere-vertices-last-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.698454 | 91/32 | 0 | 48 | 11 | 60 | 96 | 661 | 0 | 0 | incomplete |
| basis | 1.001616 | 95/32 | 0 | 48 | 15 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 26.186376 | 91/32 | 0 | 47 | 12 | 60 | 96 | 642 | 0 | 0 | incomplete |
| a43 | 26.208516 | 91/32 | 0 | 48 | 11 | 60 | 95 | 689 | 6 | 0 | incomplete |
| a43-order | 76.816201 | 81/32 | 0 | 46 | 3 | 100 | 176 | 575 | 1478 | 0 | incomplete |
| a43-tie | 75.92815 | 81/32 | 0 | 46 | 3 | 100 | 175 | 581 | 1463 | 0 | incomplete |
| a44 | 44.519416 | 88/32 | 0 | 46 | 10 | 112 | 179 | 1094 | 0 | 0 | incomplete |
| a44-paper | 44.736069 | 88/32 | 0 | 46 | 10 | 112 | 179 | 1094 | 0 | 0 | incomplete |
| grouped | 44.607278 | 83/32 | 0 | 45 | 6 | 107 | 181 | 1128 | 0 | 0 | incomplete |
| recursive | 77.369077 | 81/32 | 0 | 48 | 1 | 123 | 341 | 1988 | 0 | 0 | incomplete |
| btulshor | 84.959244 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 520 | completed |
## d4-affine-slice-shuffled-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 19.24826 | 60/4 | 0 | 20 | 36 | 57 | 96 | 320 | 0 | 0 | incomplete |
| basis | 0.290546 | 85/4 | 0 | 21 | 60 | 0 | 0 | 0 | 4 | 0 | complete |
| ordered | 19.250565 | 67/4 | 0 | 21 | 42 | 63 | 96 | 311 | 0 | 0 | incomplete |
| a43 | 17.286515 | 64/4 | 0 | 21 | 39 | 61 | 85 | 287 | 4 | 0 | incomplete |
| a43-order | 18.739525 | 52/4 | 0 | 19 | 29 | 50 | 96 | 304 | 15 | 0 | incomplete |
| a43-tie | 18.628475 | 57/4 | 0 | 20 | 33 | 56 | 93 | 296 | 19 | 0 | incomplete |
| a44 | 14.799134 | 4/4 | 0 | 0 | 0 | 0 | 96 | 250 | 0 | 0 | complete |
| a44-paper | 14.747938 | 4/4 | 0 | 0 | 0 | 0 | 96 | 250 | 0 | 0 | complete |
| grouped | 28.719295 | 45/4 | 0 | 18 | 23 | 90 | 156 | 499 | 0 | 0 | incomplete |
| recursive | 31.971316 | 18/4 | 0 | 9 | 5 | 67 | 193 | 450 | 0 | 0 | incomplete |
| btulshor | 49.687016 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 337 | completed |
## d4-affine-slice-vertices-first-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 19.118422 | 55/4 | 0 | 20 | 31 | 51 | 96 | 310 | 0 | 0 | incomplete |
| basis | 0.403831 | 44/4 | 0 | 9 | 31 | 0 | 0 | 0 | 3 | 0 | complete |
| ordered | 18.908894 | 52/4 | 0 | 17 | 31 | 48 | 96 | 315 | 0 | 0 | incomplete |
| a43 | 8.442669 | 31/4 | 0 | 9 | 18 | 27 | 44 | 132 | 3 | 0 | incomplete |
| a43-order | 19.10152 | 55/4 | 0 | 20 | 31 | 52 | 97 | 310 | 3 | 0 | incomplete |
| a43-tie | 19.313354 | 55/4 | 0 | 20 | 31 | 52 | 97 | 310 | 5 | 0 | incomplete |
| a44 | 14.814847 | 4/4 | 0 | 0 | 0 | 0 | 96 | 255 | 0 | 0 | complete |
| a44-paper | 14.729361 | 4/4 | 0 | 0 | 0 | 0 | 96 | 255 | 0 | 0 | complete |
| grouped | 15.21805 | 4/4 | 0 | 0 | 0 | 0 | 98 | 259 | 0 | 0 | complete |
| recursive | 32.14236 | 18/4 | 0 | 9 | 5 | 67 | 193 | 450 | 0 | 0 | incomplete |
| btulshor | 43.550835 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 285 | completed |
## d4-affine-slice-vertices-last-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 18.94144 | 53/4 | 0 | 20 | 29 | 49 | 96 | 319 | 0 | 0 | incomplete |
| basis | 0.423457 | 85/4 | 0 | 21 | 60 | 0 | 0 | 0 | 3 | 0 | complete |
| ordered | 19.231916 | 71/4 | 0 | 21 | 46 | 67 | 96 | 313 | 0 | 0 | incomplete |
| a43 | 17.082224 | 51/4 | 0 | 21 | 26 | 47 | 85 | 272 | 3 | 0 | incomplete |
| a43-order | 19.084827 | 53/4 | 0 | 20 | 29 | 50 | 97 | 319 | 5 | 0 | incomplete |
| a43-tie | 19.134625 | 53/4 | 0 | 20 | 29 | 50 | 97 | 319 | 4 | 0 | incomplete |
| a44 | 14.940285 | 4/4 | 0 | 0 | 0 | 0 | 96 | 271 | 0 | 0 | complete |
| a44-paper | 14.851794 | 4/4 | 0 | 0 | 0 | 0 | 96 | 271 | 0 | 0 | complete |
| grouped | 26.824737 | 37/4 | 0 | 19 | 14 | 72 | 149 | 473 | 0 | 0 | incomplete |
| recursive | 32.327094 | 18/4 | 0 | 9 | 5 | 67 | 193 | 450 | 0 | 0 | incomplete |
| btulshor | 50.761405 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 342 | completed |
## d4-ill-conditioned-simplex-shuffled-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.444783 | 90/5 | 0 | 80 | 5 | 85 | 96 | 680 | 0 | 0 | incomplete |
| basis | 1.176153 | 96/5 | 0 | 84 | 7 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 24.509657 | 89/5 | 0 | 81 | 3 | 84 | 96 | 609 | 0 | 0 | incomplete |
| a43 | 26.291557 | 90/5 | 0 | 80 | 5 | 85 | 96 | 680 | 5 | 0 | incomplete |
| a43-order | 26.140975 | 90/5 | 0 | 80 | 5 | 86 | 96 | 680 | 41 | 0 | incomplete |
| a43-tie | 26.002687 | 90/5 | 0 | 80 | 5 | 86 | 96 | 680 | 43 | 0 | incomplete |
| a44 | 17.55038 | 5/5 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | complete |
| a44-paper | 17.54633 | 5/5 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | complete |
| grouped | 46.823598 | 89/5 | 0 | 81 | 3 | 120 | 187 | 1354 | 0 | 0 | incomplete |
| recursive | 80.15035 | 80/5 | 0 | 74 | 1 | 170 | 353 | 2051 | 0 | 0 | incomplete |
| btulshor | 55.349797 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 389 | completed |
## d4-ill-conditioned-simplex-vertices-first-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.751463 | 91/5 | 0 | 83 | 3 | 86 | 96 | 676 | 0 | 0 | incomplete |
| basis | 1.832955 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 25.118895 | 92/5 | 0 | 84 | 3 | 87 | 96 | 666 | 0 | 0 | incomplete |
| a43 | 2.811592 | 5/5 | 0 | 0 | 0 | 0 | 5 | 4 | 5 | 0 | complete |
| a43-order | 25.826473 | 91/5 | 0 | 83 | 3 | 87 | 97 | 676 | 9 | 0 | incomplete |
| a43-tie | 25.727017 | 91/5 | 0 | 83 | 3 | 87 | 97 | 676 | 11 | 0 | incomplete |
| a44 | 17.55031 | 5/5 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | complete |
| a44-paper | 17.487103 | 5/5 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | complete |
| grouped | 46.793005 | 87/5 | 0 | 79 | 3 | 115 | 183 | 1393 | 0 | 0 | incomplete |
| recursive | 80.591196 | 80/5 | 0 | 74 | 1 | 170 | 353 | 2051 | 0 | 0 | incomplete |
| btulshor | 53.008247 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | completed |
## d4-ill-conditioned-simplex-vertices-last-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.435423 | 92/5 | 0 | 83 | 4 | 87 | 96 | 666 | 0 | 0 | incomplete |
| basis | 0.618388 | 96/5 | 0 | 84 | 7 | 0 | 0 | 0 | 11 | 0 | complete |
| ordered | 25.334569 | 92/5 | 0 | 84 | 3 | 87 | 96 | 666 | 0 | 0 | incomplete |
| a43 | 25.876969 | 92/5 | 0 | 83 | 4 | 87 | 96 | 666 | 11 | 0 | incomplete |
| a43-order | 26.089431 | 89/5 | 0 | 80 | 4 | 86 | 96 | 667 | 26 | 0 | incomplete |
| a43-tie | 28.563612 | 92/5 | 0 | 83 | 4 | 92 | 101 | 666 | 89 | 0 | incomplete |
| a44 | 17.652 | 5/5 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | complete |
| a44-paper | 17.673792 | 5/5 | 0 | 0 | 0 | 0 | 96 | 377 | 0 | 0 | complete |
| grouped | 46.564548 | 88/5 | 0 | 81 | 2 | 116 | 186 | 1286 | 0 | 0 | incomplete |
| recursive | 80.223122 | 80/5 | 0 | 74 | 1 | 170 | 353 | 2051 | 0 | 0 | incomplete |
| btulshor | 55.861253 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 387 | completed |
## d5-simplex-shuffled-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.189394 | 93/6 | 0 | 85 | 2 | 87 | 96 | 947 | 0 | 0 | incomplete |
| basis | 1.274421 | 95/6 | 0 | 86 | 3 | 0 | 0 | 0 | 23 | 0 | complete |
| ordered | 28.185622 | 91/6 | 0 | 81 | 4 | 86 | 96 | 965 | 0 | 0 | incomplete |
| a43 | 29.121096 | 94/6 | 0 | 85 | 3 | 89 | 95 | 934 | 23 | 0 | incomplete |
| a43-order | 31.019983 | 93/6 | 0 | 85 | 2 | 92 | 101 | 947 | 68 | 0 | incomplete |
| a43-tie | 30.678382 | 93/6 | 0 | 85 | 2 | 91 | 100 | 947 | 62 | 0 | incomplete |
| a44 | 16.513074 | 6/6 | 0 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | complete |
| a44-paper | 16.511677 | 6/6 | 0 | 0 | 0 | 0 | 96 | 501 | 0 | 0 | complete |
| grouped | 50.551803 | 90/6 | 0 | 82 | 2 | 138 | 187 | 1704 | 0 | 0 | incomplete |
| recursive | 82.279711 | 80/6 | 0 | 74 | 0 | 127 | 346 | 2395 | 0 | 0 | incomplete |
| btulshor | 79.402468 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 595 | completed |
## d5-simplex-vertices-first-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.196307 | 94/6 | 0 | 85 | 3 | 89 | 96 | 901 | 0 | 0 | incomplete |
| basis | 0.723711 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 28.241496 | 93/6 | 0 | 83 | 4 | 88 | 96 | 934 | 0 | 0 | incomplete |
| a43 | 1.805646 | 6/6 | 0 | 0 | 0 | 0 | 6 | 5 | 6 | 0 | complete |
| a43-order | 28.38181 | 94/6 | 0 | 85 | 3 | 90 | 97 | 901 | 7 | 0 | incomplete |
| a43-tie | 28.380413 | 94/6 | 0 | 85 | 3 | 90 | 97 | 901 | 7 | 0 | incomplete |
| a44 | 16.361165 | 6/6 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | 0 | complete |
| a44-paper | 16.525226 | 6/6 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | 0 | complete |
| grouped | 17.059803 | 6/6 | 0 | 0 | 0 | 0 | 101 | 485 | 0 | 0 | complete |
| recursive | 82.201837 | 80/6 | 0 | 74 | 0 | 127 | 346 | 2395 | 0 | 0 | incomplete |
| btulshor | 74.182556 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 570 | completed |
## d5-simplex-vertices-last-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.042094 | 91/6 | 0 | 84 | 1 | 86 | 96 | 931 | 0 | 0 | incomplete |
| basis | 1.05749 | 94/6 | 0 | 86 | 2 | 0 | 0 | 0 | 14 | 0 | complete |
| ordered | 28.11913 | 95/6 | 0 | 85 | 4 | 90 | 96 | 947 | 0 | 0 | incomplete |
| a43 | 28.693657 | 90/6 | 0 | 84 | 0 | 84 | 94 | 959 | 14 | 0 | incomplete |
| a43-order | 28.503684 | 91/6 | 0 | 84 | 1 | 87 | 97 | 931 | 8 | 0 | incomplete |
| a43-tie | 28.580652 | 91/6 | 0 | 84 | 1 | 87 | 97 | 931 | 9 | 0 | incomplete |
| a44 | 16.165605 | 6/6 | 0 | 0 | 0 | 0 | 97 | 430 | 0 | 0 | complete |
| a44-paper | 16.415712 | 6/6 | 0 | 0 | 0 | 0 | 97 | 430 | 0 | 0 | complete |
| grouped | 50.942989 | 91/6 | 0 | 84 | 1 | 135 | 187 | 1670 | 0 | 0 | incomplete |
| recursive | 81.998799 | 80/6 | 0 | 74 | 0 | 127 | 346 | 2395 | 0 | 0 | incomplete |
| btulshor | 80.056821 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 580 | completed |
## d5-cube-shuffled-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.369837 | 81/32 | 0 | 48 | 1 | 50 | 96 | 839 | 0 | 0 | incomplete |
| basis | 1.251094 | 96/32 | 0 | 61 | 3 | 0 | 0 | 0 | 13 | 0 | complete |
| ordered | 23.88966 | 62/32 | 0 | 30 | 0 | 31 | 96 | 748 | 0 | 0 | incomplete |
| a43 | 26.52406 | 81/32 | 0 | 48 | 1 | 50 | 96 | 839 | 13 | 0 | incomplete |
| a43-order | 25.95938 | 81/32 | 0 | 48 | 1 | 52 | 98 | 839 | 14 | 0 | incomplete |
| a43-tie | 26.432006 | 81/32 | 0 | 48 | 1 | 52 | 98 | 839 | 27 | 0 | incomplete |
| a44 | 25.755998 | 32/32 | 0 | 0 | 0 | 0 | 122 | 894 | 0 | 0 | complete |
| a44-paper | 25.716746 | 32/32 | 0 | 0 | 0 | 0 | 122 | 894 | 0 | 0 | complete |
| grouped | 42.881733 | 73/32 | 0 | 40 | 1 | 67 | 176 | 1384 | 0 | 0 | incomplete |
| recursive | 72.796939 | 64/32 | 0 | 32 | 0 | 58 | 332 | 2162 | 0 | 0 | incomplete |
| btulshor | 119.591055 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 840 | completed |
## d5-cube-vertices-first-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.259765 | 78/32 | 0 | 46 | 0 | 46 | 96 | 835 | 0 | 0 | incomplete |
| basis | 0.977519 | 95/32 | 0 | 60 | 3 | 0 | 0 | 0 | 20 | 0 | complete |
| ordered | 25.581461 | 85/32 | 0 | 52 | 1 | 53 | 96 | 866 | 0 | 0 | incomplete |
| a43 | 25.857131 | 81/32 | 0 | 48 | 1 | 50 | 95 | 794 | 20 | 0 | incomplete |
| a43-order | 25.078034 | 77/32 | 0 | 45 | 0 | 46 | 95 | 765 | 17 | 0 | incomplete |
| a43-tie | 25.983615 | 77/32 | 0 | 45 | 0 | 46 | 95 | 765 | 44 | 0 | incomplete |
| a44 | 25.308305 | 32/32 | 0 | 0 | 0 | 0 | 122 | 855 | 0 | 0 | complete |
| a44-paper | 25.227917 | 32/32 | 0 | 0 | 0 | 0 | 122 | 855 | 0 | 0 | complete |
| grouped | 26.05213 | 32/32 | 0 | 0 | 0 | 0 | 127 | 862 | 0 | 0 | complete |
| recursive | 72.9024 | 64/32 | 0 | 32 | 0 | 58 | 332 | 2162 | 0 | 0 | incomplete |
| btulshor | 79.692656 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 593 | completed |
## d5-cube-vertices-last-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 24.535494 | 78/32 | 0 | 46 | 0 | 46 | 96 | 783 | 0 | 0 | incomplete |
| basis | 1.028784 | 95/32 | 0 | 61 | 2 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 25.209268 | 86/32 | 0 | 51 | 3 | 55 | 96 | 874 | 0 | 0 | incomplete |
| a43 | 25.427038 | 81/32 | 0 | 49 | 0 | 49 | 95 | 783 | 7 | 0 | incomplete |
| a43-order | 26.374664 | 81/32 | 0 | 49 | 0 | 50 | 97 | 779 | 45 | 0 | incomplete |
| a43-tie | 27.939702 | 77/32 | 0 | 45 | 0 | 47 | 98 | 788 | 115 | 0 | incomplete |
| a44 | 28.621227 | 34/32 | 0 | 2 | 0 | 15 | 136 | 908 | 0 | 0 | incomplete |
| a44-paper | 28.709858 | 34/32 | 0 | 2 | 0 | 15 | 136 | 908 | 0 | 0 | incomplete |
| grouped | 47.240338 | 82/32 | 0 | 50 | 0 | 59 | 189 | 1598 | 0 | 0 | incomplete |
| recursive | 72.812859 | 64/32 | 0 | 32 | 0 | 58 | 332 | 2162 | 0 | 0 | incomplete |
| btulshor | 157.212151 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1078 | completed |
## d5-crosspolytope-shuffled-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.727431 | 91/10 | 0 | 75 | 6 | 81 | 96 | 641 | 0 | 0 | incomplete |
| basis | 1.330784 | 95/10 | 0 | 79 | 6 | 0 | 0 | 0 | 11 | 0 | complete |
| ordered | 25.184263 | 89/10 | 0 | 73 | 6 | 79 | 96 | 628 | 0 | 0 | incomplete |
| a43 | 26.579652 | 91/10 | 0 | 76 | 5 | 81 | 95 | 625 | 11 | 0 | incomplete |
| a43-order | 27.228492 | 91/10 | 0 | 75 | 6 | 85 | 100 | 641 | 30 | 0 | incomplete |
| a43-tie | 25.920616 | 91/10 | 0 | 75 | 6 | 82 | 97 | 641 | 8 | 0 | incomplete |
| a44 | 16.234677 | 10/10 | 0 | 0 | 0 | 0 | 100 | 318 | 0 | 0 | complete |
| a44-paper | 16.205413 | 10/10 | 0 | 0 | 0 | 0 | 100 | 318 | 0 | 0 | complete |
| grouped | 16.812138 | 10/10 | 0 | 0 | 0 | 0 | 105 | 320 | 0 | 0 | complete |
| recursive | 78.729588 | 79/10 | 0 | 68 | 1 | 163 | 351 | 1925 | 0 | 0 | incomplete |
| btulshor | 80.913363 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 591 | completed |
## d5-crosspolytope-vertices-first-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.871166 | 89/10 | 0 | 73 | 6 | 79 | 96 | 637 | 0 | 0 | incomplete |
| basis | 0.587028 | 59/10 | 0 | 47 | 2 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 25.380591 | 90/10 | 0 | 74 | 6 | 80 | 96 | 648 | 0 | 0 | incomplete |
| a43 | 14.77203 | 57/10 | 0 | 45 | 2 | 47 | 59 | 369 | 6 | 0 | incomplete |
| a43-order | 26.958898 | 89/10 | 0 | 73 | 6 | 80 | 98 | 633 | 30 | 0 | incomplete |
| a43-tie | 27.204954 | 89/10 | 0 | 73 | 6 | 80 | 98 | 633 | 38 | 0 | incomplete |
| a44 | 17.927597 | 10/10 | 0 | 0 | 0 | 0 | 100 | 566 | 0 | 0 | complete |
| a44-paper | 17.82353 | 10/10 | 0 | 0 | 0 | 0 | 100 | 566 | 0 | 0 | complete |
| grouped | 18.480752 | 10/10 | 0 | 0 | 0 | 0 | 105 | 569 | 0 | 0 | complete |
| recursive | 79.011332 | 79/10 | 0 | 68 | 1 | 163 | 351 | 1925 | 0 | 0 | incomplete |
| btulshor | 73.946405 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 564 | completed |
## d5-crosspolytope-vertices-last-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.946107 | 92/10 | 0 | 76 | 6 | 82 | 96 | 651 | 0 | 0 | incomplete |
| basis | 0.84866 | 95/10 | 0 | 79 | 6 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 25.317591 | 91/10 | 0 | 76 | 5 | 81 | 96 | 643 | 0 | 0 | incomplete |
| a43 | 26.324864 | 88/10 | 0 | 73 | 5 | 78 | 95 | 662 | 7 | 0 | incomplete |
| a43-order | 26.276185 | 92/10 | 0 | 76 | 6 | 83 | 97 | 651 | 10 | 0 | incomplete |
| a43-tie | 26.307054 | 92/10 | 0 | 76 | 6 | 83 | 97 | 651 | 10 | 0 | incomplete |
| a44 | 16.96663 | 10/10 | 0 | 0 | 0 | 0 | 101 | 379 | 0 | 0 | complete |
| a44-paper | 16.825826 | 10/10 | 0 | 0 | 0 | 0 | 101 | 379 | 0 | 0 | complete |
| grouped | 17.540457 | 10/10 | 0 | 0 | 0 | 0 | 106 | 382 | 0 | 0 | complete |
| recursive | 78.797335 | 79/10 | 0 | 68 | 1 | 163 | 351 | 1925 | 0 | 0 | incomplete |
| btulshor | 84.154135 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 585 | completed |
## d5-sphere-shuffled-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 27.029788 | 91/32 | 0 | 47 | 12 | 60 | 96 | 724 | 0 | 0 | incomplete |
| basis | 0.990091 | 95/32 | 0 | 47 | 16 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 26.652078 | 92/32 | 0 | 45 | 15 | 60 | 96 | 740 | 0 | 0 | incomplete |
| a43 | 27.919095 | 88/32 | 0 | 47 | 9 | 56 | 95 | 747 | 9 | 0 | incomplete |
| a43-order | 29.596789 | 91/32 | 0 | 47 | 12 | 62 | 100 | 724 | 68 | 0 | incomplete |
| a43-tie | 29.517378 | 91/32 | 0 | 47 | 12 | 62 | 100 | 724 | 68 | 0 | incomplete |
| a44 | 45.048876 | 83/32 | 0 | 39 | 12 | 104 | 175 | 1248 | 0 | 0 | incomplete |
| a44-paper | 45.016889 | 83/32 | 0 | 39 | 12 | 104 | 175 | 1248 | 0 | 0 | incomplete |
| grouped | 48.075165 | 90/32 | 0 | 44 | 14 | 119 | 186 | 1296 | 0 | 0 | incomplete |
| recursive | 78.747672 | 79/32 | 0 | 44 | 3 | 116 | 340 | 2075 | 0 | 0 | incomplete |
| btulshor | 93.653657 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 621 | completed |
## d5-sphere-vertices-first-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 27.035374 | 94/32 | 0 | 46 | 16 | 62 | 96 | 731 | 0 | 0 | incomplete |
| basis | 0.906699 | 94/32 | 0 | 46 | 16 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 27.093064 | 90/32 | 0 | 46 | 12 | 58 | 96 | 739 | 0 | 0 | incomplete |
| a43 | 26.909936 | 92/32 | 0 | 46 | 14 | 61 | 94 | 702 | 7 | 0 | incomplete |
| a43-order | 36.567517 | 94/32 | 0 | 46 | 16 | 63 | 113 | 726 | 249 | 0 | incomplete |
| a43-tie | 36.6104 | 94/32 | 0 | 46 | 16 | 63 | 113 | 726 | 252 | 0 | incomplete |
| a44 | 47.414381 | 89/32 | 0 | 45 | 12 | 115 | 180 | 1341 | 0 | 0 | incomplete |
| a44-paper | 47.376387 | 89/32 | 0 | 45 | 12 | 115 | 180 | 1341 | 0 | 0 | incomplete |
| grouped | 46.923874 | 82/32 | 0 | 42 | 8 | 106 | 181 | 1271 | 0 | 0 | incomplete |
| recursive | 78.709606 | 79/32 | 0 | 44 | 3 | 116 | 340 | 2075 | 0 | 0 | incomplete |
| btulshor | 82.288838 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 620 | completed |
## d5-sphere-vertices-last-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 26.479774 | 90/32 | 0 | 46 | 12 | 58 | 96 | 689 | 0 | 0 | incomplete |
| basis | 1.058398 | 93/32 | 0 | 47 | 14 | 0 | 0 | 0 | 13 | 0 | complete |
| ordered | 27.157109 | 90/32 | 0 | 46 | 12 | 58 | 96 | 739 | 0 | 0 | incomplete |
| a43 | 27.064916 | 87/32 | 0 | 46 | 9 | 56 | 93 | 717 | 13 | 0 | incomplete |
| a43-order | 30.813169 | 89/32 | 0 | 46 | 11 | 64 | 100 | 734 | 117 | 0 | incomplete |
| a43-tie | 29.158175 | 88/32 | 0 | 46 | 10 | 62 | 96 | 705 | 109 | 0 | incomplete |
| a44 | 47.412285 | 89/32 | 0 | 45 | 12 | 115 | 180 | 1341 | 0 | 0 | incomplete |
| a44-paper | 47.389097 | 89/32 | 0 | 45 | 12 | 115 | 180 | 1341 | 0 | 0 | incomplete |
| grouped | 45.496706 | 77/32 | 0 | 42 | 3 | 96 | 177 | 1255 | 0 | 0 | incomplete |
| recursive | 78.784476 | 79/32 | 0 | 44 | 3 | 116 | 340 | 2075 | 0 | 0 | incomplete |
| btulshor | 100.669779 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 621 | completed |
## d5-affine-slice-shuffled-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 21.989091 | 86/8 | 0 | 62 | 16 | 78 | 96 | 501 | 0 | 0 | incomplete |
| basis | 0.442454 | 94/8 | 0 | 65 | 21 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 21.838301 | 86/8 | 0 | 62 | 16 | 78 | 96 | 502 | 0 | 0 | incomplete |
| a43 | 21.967649 | 81/8 | 0 | 60 | 13 | 73 | 94 | 522 | 7 | 0 | incomplete |
| a43-order | 22.165445 | 86/8 | 0 | 62 | 16 | 79 | 97 | 501 | 6 | 0 | incomplete |
| a43-tie | 22.159508 | 86/8 | 0 | 62 | 16 | 79 | 97 | 501 | 5 | 0 | incomplete |
| a44 | 16.780217 | 8/8 | 0 | 0 | 0 | 0 | 99 | 382 | 0 | 0 | complete |
| a44-paper | 16.775118 | 8/8 | 0 | 0 | 0 | 0 | 99 | 382 | 0 | 0 | complete |
| grouped | 38.058728 | 77/8 | 0 | 59 | 10 | 117 | 176 | 934 | 0 | 0 | incomplete |
| recursive | 57.135236 | 54/8 | 0 | 41 | 5 | 172 | 294 | 1252 | 0 | 0 | incomplete |
| btulshor | 74.195871 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 535 | completed |
## d5-affine-slice-vertices-first-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 21.759378 | 86/8 | 0 | 61 | 17 | 78 | 96 | 479 | 0 | 0 | incomplete |
| basis | 0.47563 | 73/8 | 0 | 45 | 20 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 22.70484 | 86/8 | 0 | 64 | 14 | 79 | 96 | 504 | 0 | 0 | incomplete |
| a43 | 16.017394 | 62/8 | 0 | 41 | 13 | 54 | 73 | 325 | 5 | 0 | incomplete |
| a43-order | 21.709511 | 79/8 | 0 | 58 | 13 | 72 | 94 | 493 | 18 | 0 | incomplete |
| a43-tie | 21.782636 | 79/8 | 0 | 58 | 13 | 72 | 94 | 493 | 20 | 0 | incomplete |
| a44 | 16.808712 | 8/8 | 0 | 0 | 0 | 0 | 99 | 372 | 0 | 0 | complete |
| a44-paper | 16.69871 | 8/8 | 0 | 0 | 0 | 0 | 99 | 372 | 0 | 0 | complete |
| grouped | 17.333441 | 8/8 | 0 | 0 | 0 | 0 | 102 | 399 | 0 | 0 | complete |
| recursive | 57.222608 | 54/8 | 0 | 41 | 5 | 172 | 294 | 1252 | 0 | 0 | incomplete |
| btulshor | 54.721887 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 381 | completed |
## d5-affine-slice-vertices-last-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 22.223413 | 85/8 | 0 | 63 | 14 | 77 | 96 | 524 | 0 | 0 | incomplete |
| basis | 0.354801 | 95/8 | 0 | 65 | 22 | 0 | 0 | 0 | 5 | 0 | complete |
| ordered | 21.904372 | 84/8 | 0 | 62 | 14 | 76 | 96 | 499 | 0 | 0 | incomplete |
| a43 | 22.185488 | 85/8 | 0 | 63 | 14 | 77 | 95 | 533 | 5 | 0 | incomplete |
| a43-order | 22.376159 | 85/8 | 0 | 63 | 14 | 78 | 97 | 524 | 6 | 0 | incomplete |
| a43-tie | 22.628013 | 85/8 | 0 | 63 | 14 | 79 | 98 | 524 | 9 | 0 | incomplete |
| a44 | 16.741174 | 8/8 | 0 | 0 | 0 | 0 | 99 | 375 | 0 | 0 | complete |
| a44-paper | 16.74285 | 8/8 | 0 | 0 | 0 | 0 | 99 | 375 | 0 | 0 | complete |
| grouped | 38.71895 | 78/8 | 0 | 60 | 10 | 116 | 178 | 943 | 0 | 0 | incomplete |
| recursive | 57.284767 | 54/8 | 0 | 41 | 5 | 172 | 294 | 1252 | 0 | 0 | incomplete |
| btulshor | 79.203315 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 561 | completed |
## d5-ill-conditioned-simplex-shuffled-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.427895 | 93/6 | 0 | 85 | 2 | 88 | 96 | 947 | 0 | 0 | incomplete |
| basis | 1.505391 | 96/6 | 0 | 87 | 3 | 0 | 0 | 0 | 18 | 0 | complete |
| ordered | 27.94158 | 92/6 | 0 | 84 | 2 | 87 | 96 | 913 | 0 | 0 | incomplete |
| a43 | 29.799119 | 93/6 | 0 | 85 | 2 | 88 | 96 | 947 | 18 | 0 | incomplete |
| a43-order | 28.626947 | 93/6 | 0 | 85 | 2 | 89 | 97 | 947 | 9 | 0 | incomplete |
| a43-tie | 28.59468 | 93/6 | 0 | 85 | 2 | 89 | 97 | 947 | 10 | 0 | incomplete |
| a44 | 45.520378 | 79/6 | 0 | 72 | 1 | 149 | 172 | 1601 | 0 | 0 | incomplete |
| a44-paper | 45.611453 | 79/6 | 0 | 72 | 1 | 149 | 172 | 1601 | 0 | 0 | incomplete |
| grouped | 51.044313 | 91/6 | 0 | 84 | 1 | 108 | 186 | 1720 | 0 | 0 | incomplete |
| recursive | 89.884022 | 85/6 | 0 | 79 | 0 | 146 | 358 | 2586 | 0 | 0 | incomplete |
| btulshor | 61.591061 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 436 | completed |
## d5-ill-conditioned-simplex-vertices-first-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.326133 | 93/6 | 0 | 85 | 2 | 88 | 96 | 951 | 0 | 0 | incomplete |
| basis | 2.166872 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | complete |
| ordered | 27.500593 | 93/6 | 0 | 85 | 2 | 88 | 96 | 874 | 0 | 0 | incomplete |
| a43 | 3.293436 | 6/6 | 0 | 0 | 0 | 0 | 6 | 5 | 6 | 0 | complete |
| a43-order | 28.668851 | 93/6 | 0 | 85 | 2 | 89 | 97 | 951 | 12 | 0 | incomplete |
| a43-tie | 28.191966 | 93/6 | 0 | 85 | 2 | 89 | 97 | 951 | 8 | 0 | incomplete |
| a44 | 44.858617 | 80/6 | 0 | 73 | 1 | 148 | 170 | 1606 | 0 | 0 | incomplete |
| a44-paper | 44.873842 | 80/6 | 0 | 73 | 1 | 148 | 170 | 1606 | 0 | 0 | incomplete |
| grouped | 48.928565 | 85/6 | 0 | 78 | 1 | 102 | 181 | 1698 | 0 | 0 | incomplete |
| recursive | 89.962103 | 85/6 | 0 | 79 | 0 | 146 | 358 | 2586 | 0 | 0 | incomplete |
| btulshor | 59.811185 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 423 | completed |
## d5-ill-conditioned-simplex-vertices-last-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.196993 | 94/6 | 0 | 87 | 1 | 88 | 96 | 934 | 0 | 0 | incomplete |
| basis | 0.855365 | 95/6 | 0 | 87 | 2 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 27.589572 | 93/6 | 0 | 85 | 2 | 88 | 96 | 874 | 0 | 0 | incomplete |
| a43 | 28.615003 | 92/6 | 0 | 86 | 0 | 86 | 95 | 924 | 7 | 0 | incomplete |
| a43-order | 41.645918 | 87/6 | 0 | 80 | 1 | 97 | 111 | 884 | 421 | 0 | incomplete |
| a43-tie | 41.841478 | 87/6 | 0 | 80 | 1 | 97 | 111 | 884 | 433 | 0 | incomplete |
| a44 | 44.846183 | 80/6 | 0 | 73 | 1 | 148 | 170 | 1606 | 0 | 0 | incomplete |
| a44-paper | 44.919518 | 80/6 | 0 | 73 | 1 | 148 | 170 | 1606 | 0 | 0 | incomplete |
| grouped | 52.511079 | 93/6 | 0 | 86 | 1 | 110 | 188 | 1797 | 0 | 0 | incomplete |
| recursive | 89.952809 | 85/6 | 0 | 79 | 0 | 146 | 358 | 2586 | 0 | 0 | incomplete |
| btulshor | 62.705468 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 431 | completed |
## d6-simplex-shuffled-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.889921 | 92/7 | 0 | 84 | 1 | 86 | 96 | 1172 | 0 | 0 | incomplete |
| basis | 31.152459 | 92/7 | 0 | 84 | 1 | 86 | 96 | 1172 | 5 | 0 | incomplete |
| ordered | 30.696735 | 90/7 | 0 | 82 | 1 | 84 | 96 | 1162 | 0 | 0 | incomplete |
| a43 | 60.701259 | 92/7 | 0 | 84 | 1 | 172 | 188 | 2323 | 5 | 0 | incomplete |
| a43-order | 31.166987 | 92/7 | 0 | 84 | 1 | 87 | 97 | 1172 | 5 | 0 | incomplete |
| a43-tie | 32.302491 | 92/7 | 0 | 84 | 1 | 88 | 98 | 1172 | 31 | 0 | incomplete |
| a44 | 17.088291 | 7/7 | 0 | 0 | 0 | 0 | 97 | 522 | 0 | 0 | complete |
| a44-paper | 17.06636 | 7/7 | 0 | 0 | 0 | 0 | 97 | 522 | 0 | 0 | complete |
| grouped | 55.373443 | 91/7 | 0 | 83 | 1 | 132 | 187 | 2086 | 0 | 0 | incomplete |
| recursive | 91.016445 | 86/7 | 0 | 78 | 1 | 122 | 360 | 2962 | 0 | 0 | incomplete |
| btulshor | 92.782556 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 685 | completed |
## d6-simplex-vertices-first-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.103219 | 92/7 | 0 | 84 | 1 | 86 | 96 | 1187 | 0 | 0 | incomplete |
| basis | 0.885746 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 30.99629 | 93/7 | 0 | 86 | 0 | 86 | 96 | 1195 | 0 | 0 | incomplete |
| a43 | 2.182168 | 7/7 | 0 | 0 | 0 | 0 | 7 | 11 | 7 | 0 | complete |
| a43-order | 31.471849 | 92/7 | 0 | 84 | 1 | 87 | 97 | 1187 | 10 | 0 | incomplete |
| a43-tie | 32.041208 | 92/7 | 0 | 84 | 1 | 87 | 97 | 1187 | 24 | 0 | incomplete |
| a44 | 16.616503 | 7/7 | 0 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | complete |
| a44-paper | 16.494906 | 7/7 | 0 | 0 | 0 | 0 | 96 | 483 | 0 | 0 | complete |
| grouped | 17.436946 | 7/7 | 0 | 0 | 0 | 0 | 102 | 485 | 0 | 0 | complete |
| recursive | 91.036066 | 86/7 | 0 | 78 | 1 | 122 | 360 | 2962 | 0 | 0 | incomplete |
| btulshor | 87.178369 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 665 | completed |
## d6-simplex-vertices-last-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.392019 | 95/7 | 0 | 86 | 2 | 89 | 96 | 1219 | 0 | 0 | incomplete |
| basis | 1.233144 | 96/7 | 0 | 87 | 2 | 0 | 0 | 0 | 13 | 0 | complete |
| ordered | 30.892224 | 93/7 | 0 | 86 | 0 | 86 | 96 | 1185 | 0 | 0 | incomplete |
| a43 | 32.579905 | 95/7 | 0 | 86 | 2 | 89 | 96 | 1219 | 13 | 0 | incomplete |
| a43-order | 31.756458 | 95/7 | 0 | 86 | 2 | 90 | 97 | 1219 | 7 | 0 | incomplete |
| a43-tie | 32.660153 | 95/7 | 0 | 86 | 2 | 91 | 98 | 1219 | 27 | 0 | incomplete |
| a44 | 17.186838 | 7/7 | 0 | 0 | 0 | 0 | 97 | 527 | 0 | 0 | complete |
| a44-paper | 17.15925 | 7/7 | 0 | 0 | 0 | 0 | 97 | 527 | 0 | 0 | complete |
| grouped | 55.521575 | 93/7 | 0 | 85 | 1 | 114 | 189 | 1985 | 0 | 0 | incomplete |
| recursive | 91.01141 | 86/7 | 0 | 78 | 1 | 122 | 360 | 2962 | 0 | 0 | incomplete |
| btulshor | 95.749054 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 683 | completed |
## d6-cube-shuffled-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.251817 | 82/64 | 0 | 17 | 1 | 19 | 96 | 1030 | 0 | 0 | incomplete |
| basis | 1.00413 | 96/64 | 0 | 30 | 2 | 0 | 0 | 0 | 11 | 0 | complete |
| ordered | 28.526299 | 84/64 | 0 | 20 | 0 | 20 | 96 | 1074 | 0 | 0 | incomplete |
| a43 | 29.38271 | 82/64 | 0 | 17 | 1 | 19 | 96 | 1030 | 11 | 0 | incomplete |
| a43-order | 35.327517 | 83/64 | 0 | 19 | 0 | 21 | 102 | 979 | 204 | 0 | incomplete |
| a43-tie | 39.578147 | 74/64 | 0 | 10 | 0 | 11 | 104 | 882 | 340 | 0 | incomplete |
| a44 | 40.512855 | 65/64 | 0 | 1 | 0 | 5 | 157 | 1388 | 0 | 0 | incomplete |
| a44-paper | 40.492179 | 65/64 | 0 | 1 | 0 | 5 | 157 | 1388 | 0 | 0 | incomplete |
| grouped | 47.993502 | 75/64 | 0 | 11 | 0 | 16 | 179 | 1684 | 0 | 0 | incomplete |
| recursive | 83.563443 | 71/64 | 0 | 7 | 0 | 9 | 357 | 2603 | 0 | 0 | incomplete |
| btulshor | 174.29667 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1047 | completed |
## d6-cube-vertices-first-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 27.792111 | 77/64 | 0 | 13 | 0 | 13 | 96 | 954 | 0 | 0 | incomplete |
| basis | 1.678322 | 94/64 | 0 | 28 | 2 | 0 | 0 | 0 | 38 | 0 | complete |
| ordered | 27.573224 | 78/64 | 0 | 14 | 0 | 14 | 96 | 965 | 0 | 0 | incomplete |
| a43 | 29.242255 | 77/64 | 0 | 13 | 0 | 13 | 94 | 970 | 38 | 0 | incomplete |
| a43-order | 72.880014 | 78/64 | 0 | 14 | 0 | 15 | 158 | 1068 | 1086 | 0 | incomplete |
| a43-tie | 61.674929 | 82/64 | 0 | 18 | 0 | 19 | 138 | 1006 | 877 | 0 | incomplete |
| a44 | 38.992794 | 65/64 | 0 | 1 | 0 | 5 | 157 | 1314 | 0 | 0 | incomplete |
| a44-paper | 38.929866 | 65/64 | 0 | 1 | 0 | 5 | 157 | 1314 | 0 | 0 | incomplete |
| grouped | 40.212318 | 66/64 | 0 | 2 | 0 | 8 | 165 | 1323 | 0 | 0 | incomplete |
| recursive | 83.713882 | 71/64 | 0 | 7 | 0 | 9 | 357 | 2603 | 0 | 0 | incomplete |
| btulshor | 115.82095 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 737 | completed |
## d6-cube-vertices-last-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 27.59201 | 86/64 | 0 | 22 | 0 | 23 | 96 | 1000 | 0 | 0 | incomplete |
| basis | 1.313183 | 96/64 | 0 | 30 | 2 | 0 | 0 | 0 | 17 | 0 | complete |
| ordered | 27.456584 | 84/64 | 0 | 20 | 0 | 20 | 96 | 974 | 0 | 0 | incomplete |
| a43 | 28.972522 | 86/64 | 0 | 22 | 0 | 23 | 96 | 1000 | 17 | 0 | incomplete |
| a43-order | 27.758237 | 78/64 | 0 | 13 | 1 | 16 | 97 | 946 | 27 | 0 | incomplete |
| a43-tie | 27.144038 | 78/64 | 0 | 13 | 1 | 16 | 97 | 946 | 16 | 0 | incomplete |
| a44 | 39.471286 | 66/64 | 0 | 2 | 0 | 6 | 158 | 1345 | 0 | 0 | incomplete |
| a44-paper | 39.7494 | 66/64 | 0 | 2 | 0 | 6 | 158 | 1345 | 0 | 0 | incomplete |
| grouped | 50.264576 | 83/64 | 0 | 19 | 0 | 21 | 188 | 1836 | 0 | 0 | incomplete |
| recursive | 84.177984 | 71/64 | 0 | 7 | 0 | 9 | 357 | 2603 | 0 | 0 | incomplete |
| btulshor | 181.567351 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1162 | completed |
## d6-crosspolytope-shuffled-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 26.886248 | 88/12 | 0 | 76 | 0 | 76 | 96 | 687 | 0 | 0 | incomplete |
| basis | 0.972212 | 94/12 | 0 | 80 | 2 | 0 | 0 | 0 | 13 | 0 | complete |
| ordered | 27.457561 | 91/12 | 0 | 79 | 0 | 79 | 96 | 764 | 0 | 0 | incomplete |
| a43 | 27.232808 | 86/12 | 0 | 74 | 0 | 74 | 94 | 661 | 13 | 0 | incomplete |
| a43-order | 27.14334 | 88/12 | 0 | 76 | 0 | 77 | 97 | 687 | 6 | 0 | incomplete |
| a43-tie | 26.876959 | 88/12 | 0 | 76 | 0 | 77 | 97 | 687 | 4 | 0 | incomplete |
| a44 | 16.818415 | 12/12 | 0 | 0 | 0 | 0 | 101 | 334 | 0 | 0 | complete |
| a44-paper | 16.730344 | 12/12 | 0 | 0 | 0 | 0 | 101 | 334 | 0 | 0 | complete |
| grouped | 17.499731 | 12/12 | 0 | 0 | 0 | 0 | 107 | 338 | 0 | 0 | complete |
| recursive | 83.566928 | 83/12 | 0 | 71 | 0 | 158 | 362 | 2129 | 0 | 0 | incomplete |
| btulshor | 94.325925 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 676 | completed |
## d6-crosspolytope-vertices-first-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 26.687266 | 88/12 | 0 | 76 | 0 | 76 | 96 | 681 | 0 | 0 | incomplete |
| basis | 0.575085 | 64/12 | 0 | 51 | 1 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 26.054071 | 86/12 | 0 | 74 | 0 | 74 | 96 | 690 | 0 | 0 | incomplete |
| a43 | 16.897267 | 61/12 | 0 | 49 | 0 | 49 | 64 | 463 | 7 | 0 | incomplete |
| a43-order | 28.774936 | 91/12 | 0 | 79 | 0 | 80 | 97 | 719 | 51 | 0 | incomplete |
| a43-tie | 28.828017 | 91/12 | 0 | 79 | 0 | 80 | 97 | 719 | 55 | 0 | incomplete |
| a44 | 17.041772 | 12/12 | 0 | 0 | 0 | 0 | 101 | 398 | 0 | 0 | complete |
| a44-paper | 17.085423 | 12/12 | 0 | 0 | 0 | 0 | 101 | 398 | 0 | 0 | complete |
| grouped | 17.884075 | 12/12 | 0 | 0 | 0 | 0 | 107 | 402 | 0 | 0 | complete |
| recursive | 84.173369 | 83/12 | 0 | 71 | 0 | 158 | 362 | 2129 | 0 | 0 | incomplete |
| btulshor | 86.866296 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 658 | completed |
## d6-crosspolytope-vertices-last-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 26.770728 | 92/12 | 0 | 80 | 0 | 80 | 96 | 682 | 0 | 0 | incomplete |
| basis | 27.097661 | 92/12 | 0 | 80 | 0 | 80 | 96 | 682 | 8 | 0 | incomplete |
| ordered | 26.716669 | 90/12 | 0 | 78 | 0 | 78 | 96 | 744 | 0 | 0 | incomplete |
| a43 | 52.83688 | 88/12 | 0 | 76 | 0 | 156 | 188 | 1386 | 8 | 0 | incomplete |
| a43-order | 27.245867 | 92/12 | 0 | 80 | 0 | 81 | 97 | 682 | 13 | 0 | incomplete |
| a43-tie | 27.648301 | 92/12 | 0 | 80 | 0 | 82 | 98 | 682 | 21 | 0 | incomplete |
| a44 | 17.295999 | 12/12 | 0 | 0 | 0 | 0 | 102 | 398 | 0 | 0 | complete |
| a44-paper | 17.186346 | 12/12 | 0 | 0 | 0 | 0 | 102 | 398 | 0 | 0 | complete |
| grouped | 18.153738 | 12/12 | 0 | 0 | 0 | 0 | 108 | 403 | 0 | 0 | complete |
| recursive | 84.110092 | 83/12 | 0 | 71 | 0 | 158 | 362 | 2129 | 0 | 0 | incomplete |
| btulshor | 100.73937 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 680 | completed |
## d6-sphere-shuffled-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.55877 | 87/32 | 0 | 45 | 10 | 55 | 96 | 787 | 0 | 0 | incomplete |
| basis | 1.321495 | 93/32 | 0 | 46 | 15 | 0 | 0 | 0 | 13 | 0 | complete |
| ordered | 28.733307 | 87/32 | 0 | 44 | 11 | 56 | 96 | 802 | 0 | 0 | incomplete |
| a43 | 28.994729 | 85/32 | 0 | 45 | 8 | 53 | 93 | 781 | 13 | 0 | incomplete |
| a43-order | 88.482314 | 80/32 | 0 | 43 | 5 | 99 | 171 | 717 | 1702 | 0 | incomplete |
| a43-tie | 87.846675 | 80/32 | 0 | 43 | 5 | 99 | 171 | 717 | 1705 | 0 | incomplete |
| a44 | 47.160968 | 84/32 | 0 | 44 | 8 | 104 | 173 | 1372 | 0 | 0 | incomplete |
| a44-paper | 47.230252 | 84/32 | 0 | 44 | 8 | 104 | 173 | 1372 | 0 | 0 | incomplete |
| grouped | 48.744512 | 83/32 | 0 | 43 | 8 | 106 | 181 | 1358 | 0 | 0 | incomplete |
| recursive | 77.061 | 73/32 | 0 | 39 | 2 | 94 | 327 | 2076 | 0 | 0 | incomplete |
| btulshor | 112.06702 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 745 | completed |
## d6-sphere-vertices-first-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.276744 | 90/32 | 0 | 46 | 12 | 58 | 96 | 781 | 0 | 0 | incomplete |
| basis | 1.149402 | 95/32 | 0 | 46 | 17 | 0 | 0 | 0 | 10 | 0 | complete |
| ordered | 28.58461 | 89/32 | 0 | 43 | 14 | 57 | 96 | 809 | 0 | 0 | incomplete |
| a43 | 29.69958 | 85/32 | 0 | 45 | 8 | 53 | 95 | 800 | 10 | 0 | incomplete |
| a43-order | 38.518205 | 90/32 | 0 | 46 | 12 | 59 | 110 | 779 | 226 | 0 | incomplete |
| a43-tie | 32.003134 | 90/32 | 0 | 46 | 12 | 59 | 102 | 779 | 99 | 0 | incomplete |
| a44 | 46.240718 | 82/32 | 0 | 43 | 7 | 100 | 171 | 1315 | 0 | 0 | incomplete |
| a44-paper | 46.250985 | 82/32 | 0 | 43 | 7 | 100 | 171 | 1315 | 0 | 0 | incomplete |
| grouped | 47.549361 | 83/32 | 0 | 45 | 6 | 102 | 177 | 1360 | 0 | 0 | incomplete |
| recursive | 76.884502 | 73/32 | 0 | 39 | 2 | 94 | 327 | 2076 | 0 | 0 | incomplete |
| btulshor | 101.595775 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 745 | completed |
## d6-sphere-vertices-last-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.329894 | 86/32 | 0 | 45 | 9 | 55 | 96 | 791 | 0 | 0 | incomplete |
| basis | 28.436893 | 86/32 | 0 | 45 | 9 | 55 | 96 | 791 | 7 | 0 | incomplete |
| ordered | 28.511625 | 89/32 | 0 | 43 | 14 | 57 | 96 | 809 | 0 | 0 | incomplete |
| a43 | 53.262007 | 83/32 | 0 | 44 | 7 | 106 | 182 | 1514 | 7 | 0 | incomplete |
| a43-order | 28.912801 | 86/32 | 0 | 45 | 9 | 57 | 98 | 791 | 17 | 0 | incomplete |
| a43-tie | 28.983272 | 86/32 | 0 | 45 | 9 | 57 | 98 | 791 | 20 | 0 | incomplete |
| a44 | 46.057659 | 82/32 | 0 | 43 | 7 | 100 | 171 | 1316 | 0 | 0 | incomplete |
| a44-paper | 46.03489 | 82/32 | 0 | 43 | 7 | 100 | 171 | 1316 | 0 | 0 | incomplete |
| grouped | 47.437822 | 83/32 | 0 | 45 | 6 | 102 | 177 | 1360 | 0 | 0 | incomplete |
| recursive | 76.761787 | 73/32 | 0 | 39 | 2 | 94 | 327 | 2076 | 0 | 0 | incomplete |
| btulshor | 120.270116 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 747 | completed |
## d6-affine-slice-shuffled-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 23.880212 | 83/16 | 0 | 63 | 4 | 67 | 96 | 630 | 0 | 0 | incomplete |
| basis | 0.456283 | 96/16 | 0 | 72 | 8 | 0 | 0 | 0 | 8 | 0 | complete |
| ordered | 24.042247 | 86/16 | 0 | 65 | 5 | 70 | 96 | 677 | 0 | 0 | incomplete |
| a43 | 24.139538 | 83/16 | 0 | 63 | 4 | 67 | 96 | 630 | 8 | 0 | incomplete |
| a43-order | 23.967096 | 83/16 | 0 | 63 | 4 | 68 | 97 | 630 | 4 | 0 | incomplete |
| a43-tie | 23.953965 | 83/16 | 0 | 63 | 4 | 68 | 97 | 630 | 4 | 0 | incomplete |
| a44 | 20.19077 | 17/16 | 0 | 1 | 0 | 2 | 107 | 574 | 0 | 0 | incomplete |
| a44-paper | 20.113593 | 17/16 | 0 | 1 | 0 | 2 | 107 | 574 | 0 | 0 | incomplete |
| grouped | 44.937171 | 88/16 | 0 | 67 | 5 | 116 | 187 | 1240 | 0 | 0 | incomplete |
| recursive | 73.129472 | 76/16 | 0 | 60 | 0 | 126 | 337 | 1912 | 0 | 0 | incomplete |
| btulshor | 93.77771 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 657 | completed |
## d6-affine-slice-vertices-first-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 24.490008 | 86/16 | 0 | 65 | 5 | 70 | 96 | 698 | 0 | 0 | incomplete |
| basis | 0.503426 | 96/16 | 0 | 72 | 8 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 24.082057 | 90/16 | 0 | 69 | 5 | 74 | 96 | 687 | 0 | 0 | incomplete |
| a43 | 24.873863 | 86/16 | 0 | 65 | 5 | 70 | 96 | 698 | 9 | 0 | incomplete |
| a43-order | 24.686755 | 87/16 | 0 | 68 | 3 | 72 | 96 | 665 | 20 | 0 | incomplete |
| a43-tie | 24.562225 | 86/16 | 0 | 65 | 5 | 71 | 97 | 698 | 3 | 0 | incomplete |
| a44 | 37.753494 | 74/16 | 0 | 54 | 4 | 117 | 165 | 1106 | 0 | 0 | incomplete |
| a44-paper | 37.776681 | 74/16 | 0 | 54 | 4 | 117 | 165 | 1106 | 0 | 0 | incomplete |
| grouped | 35.079844 | 65/16 | 0 | 49 | 0 | 99 | 160 | 1020 | 0 | 0 | incomplete |
| recursive | 73.333412 | 76/16 | 0 | 60 | 0 | 126 | 337 | 1912 | 0 | 0 | incomplete |
| btulshor | 67.918503 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 481 | completed |
## d6-affine-slice-vertices-last-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 25.186688 | 92/16 | 0 | 72 | 4 | 76 | 96 | 703 | 0 | 0 | incomplete |
| basis | 25.119849 | 92/16 | 0 | 72 | 4 | 76 | 96 | 703 | 6 | 0 | incomplete |
| ordered | 23.965489 | 90/16 | 0 | 69 | 5 | 74 | 96 | 667 | 0 | 0 | incomplete |
| a43 | 48.69792 | 89/16 | 0 | 70 | 3 | 149 | 188 | 1408 | 6 | 0 | incomplete |
| a43-order | 25.496861 | 92/16 | 0 | 72 | 4 | 77 | 97 | 703 | 6 | 0 | incomplete |
| a43-tie | 25.25304 | 92/16 | 0 | 72 | 4 | 77 | 97 | 703 | 11 | 0 | incomplete |
| a44 | 33.45537 | 61/16 | 0 | 43 | 2 | 91 | 152 | 976 | 0 | 0 | incomplete |
| a44-paper | 33.409203 | 61/16 | 0 | 43 | 2 | 91 | 152 | 976 | 0 | 0 | incomplete |
| grouped | 46.044525 | 88/16 | 0 | 68 | 4 | 89 | 188 | 1285 | 0 | 0 | incomplete |
| recursive | 73.677523 | 76/16 | 0 | 60 | 0 | 126 | 337 | 1912 | 0 | 0 | incomplete |
| btulshor | 122.95514 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 857 | completed |
## d6-ill-conditioned-simplex-shuffled-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.420502 | 93/7 | 0 | 86 | 0 | 86 | 96 | 1123 | 0 | 0 | incomplete |
| basis | 31.489087 | 93/7 | 0 | 86 | 0 | 86 | 96 | 1123 | 6 | 0 | incomplete |
| ordered | 30.331304 | 92/7 | 0 | 85 | 0 | 85 | 96 | 1066 | 0 | 0 | incomplete |
| a43 | 60.520268 | 92/7 | 0 | 85 | 0 | 171 | 189 | 2209 | 6 | 0 | incomplete |
| a43-order | 35.739645 | 89/7 | 0 | 82 | 0 | 87 | 100 | 1062 | 172 | 0 | incomplete |
| a43-tie | 36.890305 | 90/7 | 0 | 82 | 1 | 89 | 101 | 1069 | 194 | 0 | incomplete |
| a44 | 48.014995 | 81/7 | 0 | 74 | 0 | 149 | 171 | 1689 | 0 | 0 | incomplete |
| a44-paper | 48.016952 | 81/7 | 0 | 74 | 0 | 149 | 171 | 1689 | 0 | 0 | incomplete |
| grouped | 55.531401 | 91/7 | 0 | 84 | 0 | 100 | 188 | 2021 | 0 | 0 | incomplete |
| recursive | 96.427816 | 86/7 | 0 | 79 | 0 | 147 | 361 | 2747 | 0 | 0 | incomplete |
| btulshor | 72.401148 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 496 | completed |
## d6-ill-conditioned-simplex-vertices-first-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.306029 | 91/7 | 0 | 84 | 0 | 84 | 96 | 1151 | 0 | 0 | incomplete |
| basis | 2.628042 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | complete |
| ordered | 30.699095 | 89/7 | 0 | 82 | 0 | 82 | 96 | 1048 | 0 | 0 | incomplete |
| a43 | 3.885072 | 7/7 | 0 | 0 | 0 | 0 | 7 | 6 | 7 | 0 | complete |
| a43-order | 31.774044 | 91/7 | 0 | 84 | 0 | 85 | 97 | 1151 | 9 | 0 | incomplete |
| a43-tie | 31.001165 | 91/7 | 0 | 84 | 0 | 85 | 97 | 1151 | 9 | 0 | incomplete |
| a44 | 47.783815 | 79/7 | 0 | 71 | 1 | 146 | 170 | 1643 | 0 | 0 | incomplete |
| a44-paper | 47.420493 | 79/7 | 0 | 71 | 1 | 146 | 170 | 1643 | 0 | 0 | incomplete |
| grouped | 54.230509 | 85/7 | 0 | 77 | 1 | 95 | 183 | 2088 | 0 | 0 | incomplete |
| recursive | 96.079368 | 86/7 | 0 | 79 | 0 | 147 | 361 | 2747 | 0 | 0 | incomplete |
| btulshor | 69.446238 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 490 | completed |
## d6-ill-conditioned-simplex-vertices-last-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.682611 | 93/7 | 0 | 85 | 1 | 87 | 96 | 1107 | 0 | 0 | incomplete |
| basis | 0.968649 | 96/7 | 0 | 87 | 2 | 0 | 0 | 0 | 13 | 0 | complete |
| ordered | 30.364338 | 89/7 | 0 | 82 | 0 | 82 | 96 | 1048 | 0 | 0 | incomplete |
| a43 | 31.34004 | 93/7 | 0 | 85 | 1 | 87 | 96 | 1107 | 13 | 0 | incomplete |
| a43-order | 37.684135 | 93/7 | 0 | 85 | 1 | 94 | 103 | 1107 | 183 | 0 | incomplete |
| a43-tie | 37.96155 | 93/7 | 0 | 85 | 1 | 94 | 103 | 1107 | 202 | 0 | incomplete |
| a44 | 46.895903 | 79/7 | 0 | 71 | 1 | 146 | 170 | 1643 | 0 | 0 | incomplete |
| a44-paper | 46.87104 | 79/7 | 0 | 71 | 1 | 146 | 170 | 1643 | 0 | 0 | incomplete |
| grouped | 55.676531 | 95/7 | 0 | 87 | 1 | 103 | 189 | 1987 | 0 | 0 | incomplete |
| recursive | 95.781976 | 86/7 | 0 | 79 | 0 | 147 | 361 | 2747 | 0 | 0 | incomplete |
| btulshor | 97.135106 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 500 | completed |
## d8-simplex-shuffled-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 33.480789 | 84/9 | 0 | 74 | 1 | 76 | 96 | 1278 | 0 | 0 | incomplete |
| basis | 1.83407 | 96/9 | 0 | 85 | 2 | 0 | 0 | 0 | 22 | 0 | complete |
| ordered | 33.283902 | 88/9 | 0 | 78 | 1 | 80 | 96 | 1291 | 0 | 0 | incomplete |
| a43 | 35.289156 | 84/9 | 0 | 74 | 1 | 76 | 96 | 1278 | 22 | 0 | incomplete |
| a43-order | 38.0499 | 80/9 | 0 | 70 | 1 | 75 | 98 | 1285 | 112 | 0 | incomplete |
| a43-tie | 37.815648 | 82/9 | 0 | 73 | 0 | 77 | 98 | 1300 | 109 | 0 | incomplete |
| a44 | 17.651772 | 9/9 | 0 | 0 | 0 | 0 | 97 | 561 | 0 | 0 | complete |
| a44-paper | 17.619924 | 9/9 | 0 | 0 | 0 | 0 | 97 | 561 | 0 | 0 | complete |
| grouped | 60.641021 | 88/9 | 0 | 78 | 1 | 115 | 188 | 2329 | 0 | 0 | incomplete |
| recursive | 90.787865 | 76/9 | 0 | 67 | 0 | 96 | 345 | 3054 | 0 | 0 | incomplete |
| btulshor | 175.499905 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 893 | completed |
## d8-simplex-vertices-first-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 34.33266 | 83/9 | 0 | 73 | 1 | 75 | 96 | 1340 | 0 | 0 | incomplete |
| basis | 1.051413 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 33.695135 | 88/9 | 0 | 77 | 2 | 80 | 96 | 1312 | 0 | 0 | incomplete |
| a43 | 2.642779 | 9/9 | 0 | 0 | 0 | 0 | 9 | 11 | 9 | 0 | complete |
| a43-order | 34.624252 | 83/9 | 0 | 73 | 1 | 76 | 97 | 1340 | 13 | 0 | incomplete |
| a43-tie | 34.753951 | 83/9 | 0 | 73 | 1 | 76 | 97 | 1340 | 17 | 0 | incomplete |
| a44 | 17.448599 | 9/9 | 0 | 0 | 0 | 0 | 96 | 535 | 0 | 0 | complete |
| a44-paper | 17.228385 | 9/9 | 0 | 0 | 0 | 0 | 96 | 535 | 0 | 0 | complete |
| grouped | 18.34098 | 9/9 | 0 | 0 | 0 | 0 | 104 | 537 | 0 | 0 | complete |
| recursive | 91.393259 | 76/9 | 0 | 67 | 0 | 96 | 345 | 3054 | 0 | 0 | incomplete |
| btulshor | 116.023856 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 855 | completed |
## d8-simplex-vertices-last-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 34.522212 | 91/9 | 0 | 81 | 1 | 83 | 96 | 1376 | 0 | 0 | incomplete |
| basis | 1.64319 | 96/9 | 0 | 85 | 2 | 0 | 0 | 0 | 22 | 0 | complete |
| ordered | 33.725516 | 85/9 | 0 | 74 | 2 | 77 | 96 | 1300 | 0 | 0 | incomplete |
| a43 | 36.13572 | 91/9 | 0 | 81 | 1 | 83 | 96 | 1376 | 22 | 0 | incomplete |
| a43-order | 34.658056 | 91/9 | 0 | 81 | 1 | 84 | 97 | 1376 | 3 | 0 | incomplete |
| a43-tie | 35.364515 | 91/9 | 0 | 81 | 1 | 84 | 97 | 1376 | 19 | 0 | incomplete |
| a44 | 17.649117 | 9/9 | 0 | 0 | 0 | 0 | 97 | 554 | 0 | 0 | complete |
| a44-paper | 17.732369 | 9/9 | 0 | 0 | 0 | 0 | 97 | 554 | 0 | 0 | complete |
| grouped | 60.578227 | 89/9 | 0 | 80 | 0 | 101 | 187 | 2290 | 0 | 0 | incomplete |
| recursive | 92.256653 | 76/9 | 0 | 67 | 0 | 96 | 345 | 3054 | 0 | 0 | incomplete |
| btulshor | 131.619944 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 888 | completed |
## d8-cube-shuffled-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 159.105039 | 258/256 | 0 | 2 | 0 | 2 | 264 | 4836 | 0 | 0 | incomplete |
| basis | 161.299984 | 258/256 | 0 | 2 | 0 | 2 | 264 | 4836 | 11 | 0 | incomplete |
| ordered | 161.036217 | 260/256 | 0 | 4 | 0 | 4 | 264 | 4852 | 0 | 0 | incomplete |
| a43 | 319.708883 | 258/256 | 0 | 2 | 0 | 4 | 522 | 9730 | 11 | 0 | incomplete |
| a43-order | 190.972059 | 258/256 | 0 | 2 | 0 | 3 | 277 | 4836 | 417 | 0 | incomplete |
| a43-tie | 169.887311 | 258/256 | 0 | 2 | 0 | 3 | 267 | 4836 | 123 | 0 | incomplete |
| a44 | 263.860267 | 257/256 | 0 | 1 | 0 | 3 | 513 | 8532 | 0 | 0 | incomplete |
| a44-paper | 263.181232 | 257/256 | 0 | 1 | 0 | 3 | 513 | 8532 | 0 | 0 | incomplete |
| grouped | 262.67524 | 260/256 | 0 | 4 | 0 | 7 | 523 | 8173 | 0 | 0 | incomplete |
| recursive | 460.900251 | 257/256 | 0 | 1 | 0 | 1 | 1442 | 15013 | 0 | 0 | incomplete |
| btulshor | 1866.411216 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4152 | completed |
## d8-cube-vertices-first-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 140.899618 | 261/256 | 0 | 5 | 0 | 5 | 264 | 4619 | 0 | 0 | incomplete |
| basis | 11.820387 | 264/256 | 0 | 6 | 2 | 0 | 0 | 0 | 178 | 0 | complete |
| ordered | 140.940685 | 260/256 | 0 | 4 | 0 | 4 | 264 | 4637 | 0 | 0 | incomplete |
| a43 | 152.736672 | 261/256 | 0 | 5 | 0 | 5 | 264 | 4619 | 178 | 0 | incomplete |
| a43-order | 670.077601 | 258/256 | 0 | 2 | 0 | 4 | 520 | 4590 | 8167 | 0 | incomplete |
| a43-tie | 161.38934 | 261/256 | 0 | 5 | 0 | 6 | 270 | 4612 | 333 | 0 | incomplete |
| a44 | 232.810422 | 259/256 | 0 | 3 | 0 | 8 | 516 | 7384 | 0 | 0 | incomplete |
| a44-paper | 230.28559 | 259/256 | 0 | 3 | 0 | 8 | 516 | 7384 | 0 | 0 | incomplete |
| grouped | 232.066647 | 259/256 | 0 | 3 | 0 | 8 | 523 | 7392 | 0 | 0 | incomplete |
| recursive | 454.366427 | 257/256 | 0 | 1 | 0 | 1 | 1442 | 15013 | 0 | 0 | incomplete |
| btulshor | 1864.746164 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2889 | completed |
## d8-cube-vertices-last-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 139.086094 | 259/256 | 0 | 3 | 0 | 3 | 264 | 4660 | 0 | 0 | incomplete |
| basis | 6.590426 | 264/256 | 0 | 6 | 2 | 0 | 0 | 0 | 65 | 0 | complete |
| ordered | 140.214973 | 260/256 | 0 | 4 | 0 | 4 | 264 | 4713 | 0 | 0 | incomplete |
| a43 | 145.54313 | 259/256 | 0 | 3 | 0 | 3 | 264 | 4660 | 65 | 0 | incomplete |
| a43-order | 140.97381 | 259/256 | 0 | 3 | 0 | 4 | 265 | 4655 | 29 | 0 | incomplete |
| a43-tie | 141.459977 | 257/256 | 0 | 1 | 0 | 2 | 264 | 4628 | 47 | 0 | incomplete |
| a44 | 230.095929 | 262/256 | 0 | 5 | 1 | 13 | 518 | 7364 | 0 | 0 | incomplete |
| a44-paper | 230.13581 | 262/256 | 0 | 5 | 1 | 13 | 518 | 7364 | 0 | 0 | incomplete |
| grouped | 237.812758 | 256/256 | 0 | 0 | 0 | 0 | 523 | 8055 | 0 | 0 | complete |
| recursive | 456.003738 | 257/256 | 0 | 1 | 0 | 1 | 1442 | 15013 | 0 | 0 | incomplete |
| btulshor | 2074.688398 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3234 | completed |
## d8-crosspolytope-shuffled-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.646949 | 88/16 | 0 | 71 | 1 | 72 | 96 | 777 | 0 | 0 | incomplete |
| basis | 28.970669 | 88/16 | 0 | 71 | 1 | 72 | 96 | 777 | 9 | 0 | incomplete |
| ordered | 28.358429 | 90/16 | 0 | 73 | 1 | 74 | 96 | 807 | 0 | 0 | incomplete |
| a43 | 54.91736 | 84/16 | 0 | 67 | 1 | 140 | 184 | 1521 | 9 | 0 | incomplete |
| a43-order | 28.76638 | 88/16 | 0 | 71 | 1 | 73 | 97 | 777 | 5 | 0 | incomplete |
| a43-tie | 29.080113 | 88/16 | 0 | 71 | 1 | 73 | 97 | 777 | 10 | 0 | incomplete |
| a44 | 17.138414 | 16/16 | 0 | 0 | 0 | 0 | 103 | 320 | 0 | 0 | complete |
| a44-paper | 17.10894 | 16/16 | 0 | 0 | 0 | 0 | 103 | 320 | 0 | 0 | complete |
| grouped | 18.169221 | 16/16 | 0 | 0 | 0 | 0 | 111 | 324 | 0 | 0 | complete |
| recursive | 87.936182 | 84/16 | 0 | 68 | 0 | 141 | 366 | 2382 | 0 | 0 | incomplete |
| btulshor | 175.59257 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 870 | completed |
## d8-crosspolytope-vertices-first-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 28.484424 | 89/16 | 0 | 72 | 1 | 73 | 96 | 784 | 0 | 0 | incomplete |
| basis | 0.699056 | 68/16 | 0 | 52 | 0 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 28.185218 | 87/16 | 0 | 70 | 1 | 71 | 96 | 785 | 0 | 0 | incomplete |
| a43 | 19.537298 | 63/16 | 0 | 47 | 0 | 47 | 68 | 551 | 9 | 0 | incomplete |
| a43-order | 31.64683 | 89/16 | 0 | 72 | 1 | 74 | 100 | 780 | 76 | 0 | incomplete |
| a43-tie | 32.092566 | 89/16 | 0 | 72 | 1 | 74 | 100 | 780 | 79 | 0 | incomplete |
| a44 | 18.36017 | 16/16 | 0 | 0 | 0 | 0 | 103 | 506 | 0 | 0 | complete |
| a44-paper | 18.303039 | 16/16 | 0 | 0 | 0 | 0 | 103 | 506 | 0 | 0 | complete |
| grouped | 19.403271 | 16/16 | 0 | 0 | 0 | 0 | 111 | 508 | 0 | 0 | complete |
| recursive | 88.73448 | 84/16 | 0 | 68 | 0 | 141 | 366 | 2382 | 0 | 0 | incomplete |
| btulshor | 155.88541 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 835 | completed |
## d8-crosspolytope-vertices-last-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 29.858158 | 88/16 | 0 | 71 | 1 | 72 | 96 | 811 | 0 | 0 | incomplete |
| basis | 29.624814 | 88/16 | 0 | 71 | 1 | 72 | 96 | 811 | 9 | 0 | incomplete |
| ordered | 27.914995 | 87/16 | 0 | 70 | 1 | 71 | 96 | 752 | 0 | 0 | incomplete |
| a43 | 63.737367 | 84/16 | 0 | 67 | 1 | 140 | 184 | 1530 | 9 | 0 | incomplete |
| a43-order | 29.290966 | 88/16 | 0 | 71 | 1 | 73 | 97 | 811 | 8 | 0 | incomplete |
| a43-tie | 29.642064 | 88/16 | 0 | 71 | 1 | 73 | 97 | 811 | 7 | 0 | incomplete |
| a44 | 17.730258 | 16/16 | 0 | 0 | 0 | 0 | 104 | 373 | 0 | 0 | complete |
| a44-paper | 18.149734 | 16/16 | 0 | 0 | 0 | 0 | 104 | 373 | 0 | 0 | complete |
| grouped | 18.824135 | 16/16 | 0 | 0 | 0 | 0 | 112 | 375 | 0 | 0 | complete |
| recursive | 89.401407 | 84/16 | 0 | 68 | 0 | 141 | 366 | 2382 | 0 | 0 | incomplete |
| btulshor | 169.643506 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 896 | completed |
## d8-sphere-shuffled-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.792582 | 91/32 | 0 | 49 | 10 | 59 | 96 | 823 | 0 | 0 | incomplete |
| basis | 1.414174 | 95/32 | 0 | 50 | 13 | 0 | 0 | 0 | 20 | 0 | complete |
| ordered | 30.974174 | 90/32 | 0 | 50 | 8 | 58 | 96 | 850 | 0 | 0 | incomplete |
| a43 | 30.909499 | 88/32 | 0 | 49 | 7 | 56 | 95 | 810 | 20 | 0 | incomplete |
| a43-order | 47.820433 | 91/32 | 0 | 50 | 9 | 74 | 115 | 832 | 374 | 0 | incomplete |
| a43-tie | 47.648761 | 91/32 | 0 | 50 | 9 | 74 | 115 | 832 | 377 | 0 | incomplete |
| a44 | 51.673093 | 83/32 | 0 | 44 | 7 | 103 | 171 | 1472 | 0 | 0 | incomplete |
| a44-paper | 52.167369 | 83/32 | 0 | 44 | 7 | 103 | 171 | 1472 | 0 | 0 | incomplete |
| grouped | 50.872977 | 83/32 | 0 | 46 | 5 | 104 | 179 | 1427 | 0 | 0 | incomplete |
| recursive | 85.556005 | 79/32 | 0 | 45 | 2 | 106 | 346 | 2180 | 0 | 0 | incomplete |
| btulshor | 193.962507 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1002 | completed |
## d8-sphere-vertices-first-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.201293 | 88/32 | 0 | 50 | 6 | 56 | 96 | 830 | 0 | 0 | incomplete |
| basis | 1.697525 | 95/32 | 0 | 50 | 13 | 0 | 0 | 0 | 14 | 0 | complete |
| ordered | 30.814512 | 89/32 | 0 | 49 | 8 | 57 | 96 | 861 | 0 | 0 | incomplete |
| a43 | 31.587669 | 89/32 | 0 | 49 | 8 | 57 | 95 | 822 | 14 | 0 | incomplete |
| a43-order | 32.309214 | 88/32 | 0 | 50 | 6 | 58 | 99 | 830 | 45 | 0 | incomplete |
| a43-tie | 32.10737 | 88/32 | 0 | 50 | 6 | 58 | 99 | 830 | 45 | 0 | incomplete |
| a44 | 47.73215 | 79/32 | 0 | 42 | 5 | 95 | 167 | 1405 | 0 | 0 | incomplete |
| a44-paper | 47.31966 | 79/32 | 0 | 42 | 5 | 95 | 167 | 1405 | 0 | 0 | incomplete |
| grouped | 51.976629 | 85/32 | 0 | 46 | 7 | 108 | 181 | 1470 | 0 | 0 | incomplete |
| recursive | 83.961912 | 79/32 | 0 | 45 | 2 | 106 | 346 | 2180 | 0 | 0 | incomplete |
| btulshor | 190.619201 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 992 | completed |
## d8-sphere-vertices-last-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 30.093526 | 92/32 | 0 | 50 | 10 | 60 | 96 | 855 | 0 | 0 | incomplete |
| basis | 1.091501 | 96/32 | 0 | 50 | 14 | 0 | 0 | 0 | 16 | 0 | complete |
| ordered | 30.817794 | 89/32 | 0 | 49 | 8 | 57 | 96 | 861 | 0 | 0 | incomplete |
| a43 | 31.225046 | 92/32 | 0 | 50 | 10 | 60 | 96 | 855 | 16 | 0 | incomplete |
| a43-order | 29.98925 | 86/32 | 0 | 49 | 5 | 55 | 95 | 823 | 23 | 0 | incomplete |
| a43-tie | 30.117551 | 86/32 | 0 | 49 | 5 | 55 | 95 | 823 | 23 | 0 | incomplete |
| a44 | 47.021569 | 79/32 | 0 | 42 | 5 | 95 | 167 | 1404 | 0 | 0 | incomplete |
| a44-paper | 47.94908 | 79/32 | 0 | 42 | 5 | 95 | 167 | 1404 | 0 | 0 | incomplete |
| grouped | 52.205082 | 88/32 | 0 | 49 | 7 | 113 | 184 | 1484 | 0 | 0 | incomplete |
| recursive | 83.808604 | 79/32 | 0 | 45 | 2 | 106 | 346 | 2180 | 0 | 0 | incomplete |
| btulshor | 198.987391 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1003 | completed |
## d8-affine-slice-shuffled-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 33.021957 | 92/64 | 0 | 28 | 0 | 28 | 96 | 1096 | 0 | 0 | incomplete |
| basis | 32.408528 | 92/64 | 0 | 28 | 0 | 28 | 96 | 1096 | 3 | 0 | incomplete |
| ordered | 31.907199 | 91/64 | 0 | 27 | 0 | 27 | 96 | 1048 | 0 | 0 | incomplete |
| a43 | 62.833597 | 91/64 | 0 | 27 | 0 | 55 | 188 | 2148 | 3 | 0 | incomplete |
| a43-order | 32.755227 | 92/64 | 0 | 28 | 0 | 29 | 97 | 1096 | 9 | 0 | incomplete |
| a43-tie | 32.710807 | 92/64 | 0 | 28 | 0 | 29 | 97 | 1096 | 8 | 0 | incomplete |
| a44 | 52.734557 | 85/64 | 0 | 21 | 0 | 45 | 176 | 1800 | 0 | 0 | incomplete |
| a44-paper | 52.815435 | 85/64 | 0 | 21 | 0 | 45 | 176 | 1800 | 0 | 0 | incomplete |
| grouped | 54.398559 | 86/64 | 0 | 22 | 0 | 38 | 184 | 1751 | 0 | 0 | incomplete |
| recursive | 94.589862 | 85/64 | 0 | 21 | 0 | 34 | 367 | 2711 | 0 | 0 | incomplete |
| btulshor | 237.082637 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1061 | completed |
## d8-affine-slice-vertices-first-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.12 | 88/64 | 0 | 24 | 0 | 24 | 96 | 1022 | 0 | 0 | incomplete |
| basis | 32.107645 | 88/64 | 0 | 24 | 0 | 24 | 96 | 1022 | 21 | 0 | incomplete |
| ordered | 31.50609 | 89/64 | 0 | 25 | 0 | 26 | 96 | 1093 | 0 | 0 | incomplete |
| a43 | 60.394758 | 87/64 | 0 | 23 | 0 | 47 | 184 | 1990 | 21 | 0 | incomplete |
| a43-order | 34.195172 | 86/64 | 0 | 22 | 0 | 23 | 101 | 975 | 77 | 0 | incomplete |
| a43-tie | 31.318354 | 88/64 | 0 | 24 | 0 | 25 | 97 | 1022 | 4 | 0 | incomplete |
| a44 | 52.325276 | 87/64 | 0 | 23 | 0 | 47 | 176 | 1732 | 0 | 0 | incomplete |
| a44-paper | 52.130975 | 87/64 | 0 | 23 | 0 | 47 | 176 | 1732 | 0 | 0 | incomplete |
| grouped | 48.858428 | 81/64 | 0 | 17 | 0 | 36 | 177 | 1518 | 0 | 0 | incomplete |
| recursive | 91.93556 | 85/64 | 0 | 21 | 0 | 34 | 367 | 2711 | 0 | 0 | incomplete |
| btulshor | 185.120605 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 737 | completed |
## d8-affine-slice-vertices-last-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 31.880794 | 93/64 | 0 | 29 | 0 | 29 | 96 | 1115 | 0 | 0 | incomplete |
| basis | 0.694795 | 95/64 | 0 | 30 | 1 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 31.833931 | 93/64 | 0 | 28 | 1 | 29 | 96 | 1069 | 0 | 0 | incomplete |
| a43 | 32.071186 | 92/64 | 0 | 28 | 0 | 28 | 95 | 1052 | 9 | 0 | incomplete |
| a43-order | 32.190896 | 93/64 | 0 | 29 | 0 | 30 | 97 | 1115 | 4 | 0 | incomplete |
| a43-tie | 31.95818 | 93/64 | 0 | 29 | 0 | 30 | 97 | 1115 | 2 | 0 | incomplete |
| a44 | 50.433727 | 82/64 | 0 | 18 | 0 | 38 | 172 | 1665 | 0 | 0 | incomplete |
| a44-paper | 50.265965 | 82/64 | 0 | 18 | 0 | 38 | 172 | 1665 | 0 | 0 | incomplete |
| grouped | 56.798696 | 91/64 | 0 | 27 | 0 | 28 | 188 | 1916 | 0 | 0 | incomplete |
| recursive | 92.767243 | 85/64 | 0 | 21 | 0 | 34 | 367 | 2711 | 0 | 0 | incomplete |
| btulshor | 228.959573 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1163 | completed |
## d8-ill-conditioned-simplex-shuffled-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 35.81985 | 91/9 | 0 | 82 | 0 | 86 | 96 | 1309 | 0 | 0 | incomplete |
| basis | 3.232387 | 96/9 | 0 | 85 | 2 | 0 | 0 | 0 | 35 | 0 | complete |
| ordered | 34.894574 | 93/9 | 0 | 82 | 2 | 87 | 96 | 1257 | 0 | 0 | incomplete |
| a43 | 38.780969 | 91/9 | 0 | 82 | 0 | 86 | 96 | 1309 | 35 | 0 | incomplete |
| a43-order | 36.881737 | 91/9 | 0 | 82 | 0 | 87 | 97 | 1309 | 33 | 0 | incomplete |
| a43-tie | 36.718654 | 91/9 | 0 | 82 | 0 | 87 | 97 | 1309 | 33 | 0 | incomplete |
| a44 | 36.338291 | 45/9 | 0 | 36 | 0 | 76 | 133 | 1259 | 0 | 0 | incomplete |
| a44-paper | 35.971199 | 45/9 | 0 | 36 | 0 | 76 | 133 | 1259 | 0 | 0 | incomplete |
| grouped | 62.334354 | 89/9 | 0 | 79 | 1 | 99 | 186 | 2301 | 0 | 0 | incomplete |
| recursive | 107.428187 | 86/9 | 0 | 77 | 0 | 159 | 360 | 2934 | 0 | 0 | incomplete |
| btulshor | 106.334034 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 601 | completed |
## d8-ill-conditioned-simplex-vertices-first-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 34.725834 | 88/9 | 0 | 79 | 0 | 81 | 96 | 1267 | 0 | 0 | incomplete |
| basis | 3.568471 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | complete |
| ordered | 35.274447 | 88/9 | 0 | 78 | 1 | 82 | 96 | 1271 | 0 | 0 | incomplete |
| a43 | 5.195665 | 9/9 | 0 | 0 | 0 | 0 | 9 | 8 | 9 | 0 | complete |
| a43-order | 36.149925 | 88/9 | 0 | 79 | 0 | 82 | 97 | 1267 | 33 | 0 | incomplete |
| a43-tie | 34.903164 | 88/9 | 0 | 79 | 0 | 82 | 97 | 1267 | 9 | 0 | incomplete |
| a44 | 36.126737 | 47/9 | 0 | 38 | 0 | 80 | 134 | 1286 | 0 | 0 | incomplete |
| a44-paper | 36.283394 | 47/9 | 0 | 38 | 0 | 80 | 134 | 1286 | 0 | 0 | incomplete |
| grouped | 55.038518 | 85/9 | 0 | 75 | 1 | 94 | 180 | 2053 | 0 | 0 | incomplete |
| recursive | 107.175704 | 86/9 | 0 | 77 | 0 | 159 | 360 | 2934 | 0 | 0 | incomplete |
| btulshor | 104.73254 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 587 | completed |
## d8-ill-conditioned-simplex-vertices-last-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | retained/true | missing | extra | dups | uncertain | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lp | 35.368593 | 92/9 | 0 | 82 | 1 | 86 | 96 | 1301 | 0 | 0 | incomplete |
| basis | 36.524699 | 92/9 | 0 | 82 | 1 | 86 | 96 | 1301 | 16 | 0 | incomplete |
| ordered | 35.269068 | 88/9 | 0 | 78 | 1 | 82 | 96 | 1271 | 0 | 0 | incomplete |
| a43 | 69.931065 | 91/9 | 0 | 81 | 1 | 170 | 188 | 2586 | 16 | 0 | incomplete |
| a43-order | 37.11438 | 92/9 | 0 | 82 | 1 | 88 | 98 | 1301 | 34 | 0 | incomplete |
| a43-tie | 35.72975 | 92/9 | 0 | 82 | 1 | 87 | 97 | 1301 | 6 | 0 | incomplete |
| a44 | 36.25818 | 47/9 | 0 | 38 | 0 | 80 | 134 | 1286 | 0 | 0 | incomplete |
| a44-paper | 36.385364 | 47/9 | 0 | 38 | 0 | 80 | 134 | 1286 | 0 | 0 | incomplete |
| grouped | 62.970896 | 89/9 | 0 | 80 | 0 | 100 | 189 | 2349 | 0 | 0 | incomplete |
| recursive | 107.088887 | 86/9 | 0 | 77 | 0 | 159 | 360 | 2934 | 0 | 0 | incomplete |
| btulshor | 123.040109 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 619 | completed |

## Files

- `datasets.csv` and `datasets/*.csv`: generated point sets and ground-truth labels.
- `raw_results.csv`: every measured repetition.
- `summary.csv`: median timing and quality/work aggregates.
