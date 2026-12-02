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
| legacy-shorikov | 90 | 90 | 90 | 0 | 4.6019194999999993 | 4.6019194999999993 | 0 | 24.866666666666667 | 0 | 0 | 0 | 0 | 0 | 0 | 9144 | 61051 | 0 |
| legacy-goranov | 90 | 90 | 90 | 0 | 7.3073169999999994 | 7.3073169999999994 | 0 | 24.866666666666667 | 0 | 0 | 0 | 0 | 0 | 0 | 15258 | 107175 | 0 |
| legacy-bulaev | 90 | 90 | 50 | 0 | 0.51941400000000004 | 0.51941400000000004 | 0 | 25.711111111111112 | 0.83333333333333337 | 0 | 0 | 0 | 0 | 0 | 1877 | 18649 | 49646 |
| legacy-kalev | 90 | 90 | 90 | 0 | 0.34473999999999999 | 0.34473999999999999 | 0 | 24.866666666666667 | 0 | 0 | 0 | 0 | 0 | 0 | 4199 | 38899 | 49588 |

Invalid exact-certificate results: 0.

### Minimal outputs by family

| algorithm | simplex | cube | crosspolytope | sphere | affine-slice | ill-conditioned-simplex |
|---|---:|---:|---:|---:|---:|---:|
| legacy-shorikov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-goranov | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| legacy-bulaev | 9/15 | 7/15 | 4/15 | 15/15 | 6/15 | 9/15 |
| legacy-kalev | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |

## d3-simplex-shuffled-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.9141539999999999 | 2.9141539999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 384 | 0 | completed |
| legacy-goranov | 3.9454400000000001 | 3.9454400000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 142 | 580 | 0 | completed |
| legacy-bulaev | 0.083949999999999997 | 0.083949999999999997 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
| legacy-kalev | 0.084369 | 0.084369 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 96 | completed |
## d3-simplex-vertices-first-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.8570929999999999 | 2.8570929999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 381 | 0 | completed |
| legacy-goranov | 3.0428730000000002 | 3.0428730000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 471 | 0 | completed |
| legacy-bulaev | 0.088628999999999999 | 0.088628999999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
| legacy-kalev | 0.076756000000000005 | 0.076756000000000005 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 96 | completed |
## d3-simplex-vertices-last-n96-s4954169985132507243

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.820776 | 2.820776 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 380 | 0 | completed |
| legacy-goranov | 3.8020550000000002 | 3.8020550000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 141 | 574 | 0 | completed |
| legacy-bulaev | 0.085904999999999995 | 0.085904999999999995 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
| legacy-kalev | 0.083391000000000007 | 0.083391000000000007 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 96 | completed |
## d3-cube-shuffled-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.5051570000000001 | 3.5051570000000001 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 470 | 0 | completed |
| legacy-goranov | 3.6767590000000001 | 3.6767590000000001 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 130 | 587 | 0 | completed |
| legacy-bulaev | 0.45962999999999998 | 0.45962999999999998 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 48 | 442 | completed |
| legacy-kalev | 0.351794 | 0.351794 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 83 | 454 | completed |
## d3-cube-vertices-first-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.345987 | 3.345987 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 475 | 0 | completed |
| legacy-goranov | 3.0096980000000002 | 3.0096980000000002 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 534 | 0 | completed |
| legacy-bulaev | 0.42226399999999997 | 0.42226399999999997 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 394 | completed |
| legacy-kalev | 0.30486000000000002 | 0.30486000000000002 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 80 | 410 | completed |
## d3-cube-vertices-last-n96-s7824651581770825942

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.398997 | 3.398997 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 455 | 0 | completed |
| legacy-goranov | 4.8308970000000002 | 4.8308970000000002 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148 | 726 | 0 | completed |
| legacy-bulaev | 0.48442400000000002 | 0.48442400000000002 | 0 | 11/8 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 49 | 481 | completed |
| legacy-kalev | 0.35402800000000001 | 0.35402800000000001 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 82 | 466 | completed |
## d3-crosspolytope-shuffled-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.9379710000000001 | 2.9379710000000001 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 387 | 0 | completed |
| legacy-goranov | 5.8539409999999998 | 5.8539409999999998 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 739 | 0 | completed |
| legacy-bulaev | 0.172649 | 0.172649 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
| legacy-kalev | 0.20624300000000001 | 0.20624300000000001 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 34 | 173 | completed |
## d3-crosspolytope-vertices-first-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.7882989999999999 | 2.7882989999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 389 | 0 | completed |
| legacy-goranov | 5.4054859999999998 | 5.4054859999999998 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.15895999999999999 | 0.15895999999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
| legacy-kalev | 0.14450299999999999 | 0.14450299999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 34 | 173 | completed |
## d3-crosspolytope-vertices-last-n96-s7021703934755263079

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.7433209999999999 | 2.7433209999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 378 | 0 | completed |
| legacy-goranov | 5.2776059999999996 | 5.2776059999999996 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 752 | 0 | completed |
| legacy-bulaev | 0.156446 | 0.156446 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 16 | 173 | completed |
| legacy-kalev | 0.164548 | 0.164548 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 34 | 173 | completed |
## d3-sphere-shuffled-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.3164440000000002 | 3.3164440000000002 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.2072039999999999 | 5.2072039999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 749 | 0 | completed |
| legacy-bulaev | 0.86708799999999997 | 0.86708799999999997 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 287 | completed |
| legacy-kalev | 0.97645999999999999 | 0.97645999999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57 | 340 | 287 | completed |
## d3-sphere-vertices-first-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.2711169999999998 | 3.2711169999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.100835 | 5.100835 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 0.82043299999999997 | 0.82043299999999997 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
| legacy-kalev | 0.87651599999999996 | 0.87651599999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57 | 340 | 282 | completed |
## d3-sphere-vertices-last-n96-s7632872428613258630

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.9435579999999999 | 2.9435579999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 456 | 0 | completed |
| legacy-goranov | 5.2618910000000003 | 5.2618910000000003 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 754 | 0 | completed |
| legacy-bulaev | 0.86205900000000002 | 0.86205900000000002 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 146 | 282 | completed |
| legacy-kalev | 0.96060599999999996 | 0.96060599999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57 | 340 | 282 | completed |
## d3-affine-slice-shuffled-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.452569 | 2.452569 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 2.2973110000000001 | 2.2973110000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 116 | 402 | 0 | completed |
| legacy-bulaev | 0.118592 | 0.118592 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
| legacy-kalev | 0.080249000000000001 | 0.080249000000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 19 | 165 | completed |
## d3-affine-slice-vertices-first-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.4179970000000002 | 2.4179970000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 342 | 0 | completed |
| legacy-goranov | 1.9346909999999999 | 1.9346909999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 108 | 358 | 0 | completed |
| legacy-bulaev | 0.13151199999999999 | 0.13151199999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 158 | completed |
| legacy-kalev | 0.10266699999999999 | 0.10266699999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 19 | 158 | completed |
## d3-affine-slice-vertices-last-n96-s8631507569687868910

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.6498020000000002 | 2.6498020000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 338 | 0 | completed |
| legacy-goranov | 2.5988880000000001 | 2.5988880000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 119 | 417 | 0 | completed |
| legacy-bulaev | 0.11928999999999999 | 0.11928999999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 157 | completed |
| legacy-kalev | 0.096870999999999999 | 0.096870999999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 19 | 157 | completed |
## d3-ill-conditioned-simplex-shuffled-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.4888170000000001 | 2.4888170000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 3.5835889999999999 | 3.5835889999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 519 | 0 | completed |
| legacy-bulaev | 0.116357 | 0.116357 | 0 | 5/4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 8 | 142 | completed |
| legacy-kalev | 0.086254999999999998 | 0.086254999999999998 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 17 | 142 | completed |
## d3-ill-conditioned-simplex-vertices-first-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.3128160000000002 | 2.3128160000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 320 | 0 | completed |
| legacy-goranov | 3.501036 | 3.501036 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 511 | 0 | completed |
| legacy-bulaev | 0.076268000000000002 | 0.076268000000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 96 | completed |
| legacy-kalev | 0.061041999999999999 | 0.061041999999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 10 | 96 | completed |
## d3-ill-conditioned-simplex-vertices-last-n96-s14780107488115441609

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.5064169999999999 | 2.5064169999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 321 | 0 | completed |
| legacy-goranov | 3.660974 | 3.660974 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 518 | 0 | completed |
| legacy-bulaev | 0.223774 | 0.223774 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 17 | 202 | completed |
| legacy-kalev | 0.116497 | 0.116497 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 23 | 202 | completed |
## d4-simplex-shuffled-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.2621739999999999 | 4.2621739999999999 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 486 | 0 | completed |
| legacy-goranov | 5.3347360000000004 | 5.3347360000000004 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 733 | 0 | completed |
| legacy-bulaev | 0.15539800000000001 | 0.15539800000000001 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 136 | completed |
| legacy-kalev | 0.13528399999999999 | 0.13528399999999999 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 30 | 136 | completed |
## d4-simplex-vertices-first-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.7244600000000001 | 3.7244600000000001 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 4.0212890000000003 | 4.0212890000000003 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 123 | 618 | 0 | completed |
| legacy-bulaev | 0.095404000000000003 | 0.095404000000000003 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
| legacy-kalev | 0.110071 | 0.110071 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 25 | 96 | completed |
## d4-simplex-vertices-last-n96-s12975741267231876978

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.6952669999999999 | 3.6952669999999999 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 487 | 0 | completed |
| legacy-goranov | 6.7632820000000002 | 6.7632820000000002 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 163 | 920 | 0 | completed |
| legacy-bulaev | 0.22572900000000001 | 0.22572900000000001 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 201 | completed |
| legacy-kalev | 0.15085899999999999 | 0.15085899999999999 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 40 | 201 | completed |
## d4-cube-shuffled-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.7386350000000004 | 4.7386350000000004 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 670 | 0 | completed |
| legacy-goranov | 6.9401219999999997 | 6.9401219999999997 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 981 | 0 | completed |
| legacy-bulaev | 1.197719 | 1.197719 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 138 | 1027 | completed |
| legacy-kalev | 0.66105400000000003 | 0.66105400000000003 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 199 | 830 | completed |
## d4-cube-vertices-first-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.9174300000000004 | 4.9174300000000004 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 618 | 0 | completed |
| legacy-goranov | 4.7075560000000003 | 4.7075560000000003 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 117 | 856 | 0 | completed |
| legacy-bulaev | 1.4450989999999999 | 1.4450989999999999 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 172 | 1068 | completed |
| legacy-kalev | 1.182704 | 1.182704 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47 | 315 | 1244 | completed |
## d4-cube-vertices-last-n96-s5352659696239748739

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.4414579999999999 | 4.4414579999999999 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 613 | 0 | completed |
| legacy-goranov | 9.0131709999999998 | 9.0131709999999998 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 173 | 1210 | 0 | completed |
| legacy-bulaev | 1.3012250000000001 | 1.3012250000000001 | 0 | 18/16 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 137 | 1073 | completed |
| legacy-kalev | 0.89739899999999995 | 0.89739899999999995 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 250 | 1206 | completed |
## d4-crosspolytope-shuffled-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.5814940000000002 | 3.5814940000000002 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 484 | 0 | completed |
| legacy-goranov | 7.8647600000000004 | 7.8647600000000004 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 184 | 976 | 0 | completed |
| legacy-bulaev | 0.31331100000000001 | 0.31331100000000001 | 0 | 10/8 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 230 | completed |
| legacy-kalev | 0.26428200000000002 | 0.26428200000000002 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 62 | 263 | completed |
## d4-crosspolytope-vertices-first-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.9974029999999998 | 3.9974029999999998 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 482 | 0 | completed |
| legacy-goranov | 7.526097 | 7.526097 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 0.263374 | 0.263374 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 227 | completed |
| legacy-kalev | 0.27014899999999997 | 0.27014899999999997 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 70 | 227 | completed |
## d4-crosspolytope-vertices-last-n96-s9679225597297696745

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.7400359999999999 | 3.7400359999999999 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 474 | 0 | completed |
| legacy-goranov | 8.2469350000000006 | 8.2469350000000006 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 977 | 0 | completed |
| legacy-bulaev | 0.314917 | 0.314917 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 30 | 227 | completed |
| legacy-kalev | 0.32518399999999997 | 0.32518399999999997 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 70 | 227 | completed |
## d4-sphere-shuffled-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.3115519999999998 | 4.3115519999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 7.3338919999999996 | 7.3338919999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 865 | 0 | completed |
| legacy-bulaev | 0.85025600000000001 | 0.85025600000000001 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
| legacy-kalev | 0.94628800000000002 | 0.94628800000000002 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 304 | 382 | completed |
## d4-sphere-vertices-first-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.6391799999999996 | 4.6391799999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 6.9508780000000003 | 6.9508780000000003 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 0.77992499999999998 | 0.77992499999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
| legacy-kalev | 1.1141179999999999 | 1.1141179999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 50 | 296 | 381 | completed |
## d4-sphere-vertices-last-n96-s4028610761522256740

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.072622 | 4.072622 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 513 | 0 | completed |
| legacy-goranov | 7.280742 | 7.280742 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 172 | 864 | 0 | completed |
| legacy-bulaev | 0.92233299999999996 | 0.92233299999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 106 | 421 | completed |
| legacy-kalev | 1.0377810000000001 | 1.0377810000000001 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 50 | 296 | 381 | completed |
## d4-affine-slice-shuffled-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.8986489999999998 | 2.8986489999999998 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 324 | 0 | completed |
| legacy-goranov | 1.9372050000000001 | 1.9372050000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 336 | 0 | completed |
| legacy-bulaev | 0.155887 | 0.155887 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 10 | 197 | completed |
| legacy-kalev | 0.096311999999999995 | 0.096311999999999995 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 20 | 196 | completed |
## d4-affine-slice-vertices-first-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.0951840000000002 | 3.0951840000000002 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 328 | 0 | completed |
| legacy-goranov | 1.677254 | 1.677254 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 287 | 0 | completed |
| legacy-bulaev | 0.23969799999999999 | 0.23969799999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 197 | completed |
| legacy-kalev | 0.13381699999999999 | 0.13381699999999999 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 19 | 140 | completed |
## d4-affine-slice-vertices-last-n96-s13861712045027401421

Points 96, true vertices 4

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.7704900000000001 | 2.7704900000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 318 | 0 | completed |
| legacy-goranov | 2.1421220000000001 | 2.1421220000000001 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107 | 363 | 0 | completed |
| legacy-bulaev | 0.175652 | 0.175652 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 13 | 196 | completed |
| legacy-kalev | 0.084439 | 0.084439 | 0 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 20 | 153 | completed |
## d4-ill-conditioned-simplex-shuffled-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.0014569999999998 | 3.0014569999999998 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 386 | 0 | completed |
| legacy-goranov | 5.4821730000000004 | 5.4821730000000004 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 717 | 0 | completed |
| legacy-bulaev | 0.13004599999999999 | 0.13004599999999999 | 0 | 6/5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 10 | 142 | completed |
| legacy-kalev | 0.10036299999999999 | 0.10036299999999999 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 21 | 142 | completed |
## d4-ill-conditioned-simplex-vertices-first-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.937551 | 2.937551 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 385 | 0 | completed |
| legacy-goranov | 5.3429080000000004 | 5.3429080000000004 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 177 | 727 | 0 | completed |
| legacy-bulaev | 0.087581000000000006 | 0.087581000000000006 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 96 | completed |
| legacy-kalev | 0.071168999999999996 | 0.071168999999999996 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 13 | 96 | completed |
## d4-ill-conditioned-simplex-vertices-last-n96-s16333132940917872950

Points 96, true vertices 5

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.6151620000000002 | 2.6151620000000002 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 397 | 0 | completed |
| legacy-goranov | 5.109915 | 5.109915 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 733 | 0 | completed |
| legacy-bulaev | 0.17544299999999999 | 0.17544299999999999 | 0 | 6/5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 16 | 186 | completed |
| legacy-kalev | 0.128719 | 0.128719 | 0 | 5/5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 27 | 186 | completed |
## d5-simplex-shuffled-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.3925689999999999 | 4.3925689999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 578 | 0 | completed |
| legacy-goranov | 7.2199799999999996 | 7.2199799999999996 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1046 | 0 | completed |
| legacy-bulaev | 0.212808 | 0.212808 | 0 | 7/6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 19 | 171 | completed |
| legacy-kalev | 0.151418 | 0.151418 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 55 | 171 | completed |
## d5-simplex-vertices-first-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.9000399999999997 | 4.9000399999999997 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 4.3385809999999996 | 4.3385809999999996 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121 | 712 | 0 | completed |
| legacy-bulaev | 0.114541 | 0.114541 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
| legacy-kalev | 0.12145499999999999 | 0.12145499999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 36 | 96 | completed |
## d5-simplex-vertices-last-n96-s7321371966042298425

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.6939359999999999 | 4.6939359999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 587 | 0 | completed |
| legacy-goranov | 8.3695780000000006 | 8.3695780000000006 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 158 | 1058 | 0 | completed |
| legacy-bulaev | 0.27384999999999998 | 0.27384999999999998 | 0 | 7/6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 19 | 192 | completed |
| legacy-kalev | 0.18829399999999999 | 0.18829399999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 55 | 192 | completed |
## d5-cube-shuffled-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.8862079999999999 | 5.8862079999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 740 | 0 | completed |
| legacy-goranov | 8.4878199999999993 | 8.4878199999999993 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 1113 | 0 | completed |
| legacy-bulaev | 2.5186389999999999 | 2.5186389999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | 257 | 1580 | completed |
| legacy-kalev | 2.024858 | 2.024858 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 | 594 | 1952 | completed |
## d5-cube-vertices-first-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.1736069999999996 | 6.1736069999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 702 | 0 | completed |
| legacy-goranov | 6.2328340000000004 | 6.2328340000000004 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 127 | 1007 | 0 | completed |
| legacy-bulaev | 4.0221970000000002 | 4.0221970000000002 | 0 | 33/32 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53 | 396 | 1897 | completed |
| legacy-kalev | 1.8839159999999999 | 1.8839159999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 84 | 650 | 1875 | completed |
## d5-cube-vertices-last-n96-s17401942433585748088

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.5646589999999998 | 4.5646589999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 704 | 0 | completed |
| legacy-goranov | 10.252376 | 10.252376 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1410 | 0 | completed |
| legacy-bulaev | 2.5176620000000001 | 2.5176620000000001 | 0 | 34/32 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | 283 | 2091 | completed |
| legacy-kalev | 1.5511189999999999 | 1.5511189999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 63 | 534 | 1682 | completed |
## d5-crosspolytope-shuffled-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.2740460000000002 | 4.2740460000000002 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 577 | 0 | completed |
| legacy-goranov | 8.5022769999999994 | 8.5022769999999994 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1176 | 0 | completed |
| legacy-bulaev | 0.40620000000000001 | 0.40620000000000001 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 312 | completed |
| legacy-kalev | 0.31002800000000003 | 0.31002800000000003 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 98 | 312 | completed |
## d5-crosspolytope-vertices-first-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.0373520000000003 | 4.0373520000000003 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 581 | 0 | completed |
| legacy-goranov | 8.4480799999999991 | 8.4480799999999991 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 0.33531100000000003 | 0.33531100000000003 | 0 | 11/10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 293 | completed |
| legacy-kalev | 0.33768599999999999 | 0.33768599999999999 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 109 | 293 | completed |
## d5-crosspolytope-vertices-last-n96-s9269079934549169694

Points 96, true vertices 10

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.8600940000000001 | 3.8600940000000001 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 569 | 0 | completed |
| legacy-goranov | 8.6708759999999998 | 8.6708759999999998 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1141 | 0 | completed |
| legacy-bulaev | 0.32267000000000001 | 0.32267000000000001 | 0 | 11/10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 48 | 293 | completed |
| legacy-kalev | 0.297597 | 0.297597 | 0 | 10/10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 109 | 293 | completed |
## d5-sphere-shuffled-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.9571009999999998 | 4.9571009999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 8.4457050000000002 | 8.4457050000000002 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.75387400000000004 | 0.75387400000000004 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
| legacy-kalev | 1.3469720000000001 | 1.3469720000000001 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 347 | 657 | completed |
## d5-sphere-vertices-first-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.7339529999999996 | 5.7339529999999996 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 647 | 0 | completed |
| legacy-goranov | 8.2645359999999997 | 8.2645359999999997 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.70191199999999998 | 0.70191199999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
| legacy-kalev | 1.235922 | 1.235922 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 347 | 657 | completed |
## d5-sphere-vertices-last-n96-s14132727037964809153

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.4480230000000001 | 4.4480230000000001 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 644 | 0 | completed |
| legacy-goranov | 7.1150070000000003 | 7.1150070000000003 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1011 | 0 | completed |
| legacy-bulaev | 0.60846299999999998 | 0.60846299999999998 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 87 | 450 | completed |
| legacy-kalev | 1.124455 | 1.124455 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 347 | 657 | completed |
## d5-affine-slice-shuffled-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.1379280000000001 | 3.1379280000000001 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 440 | 0 | completed |
| legacy-goranov | 3.4705149999999998 | 3.4705149999999998 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 573 | 0 | completed |
| legacy-bulaev | 0.45914100000000002 | 0.45914100000000002 | 0 | 11/8 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 55 | 490 | completed |
| legacy-kalev | 0.30513899999999999 | 0.30513899999999999 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 81 | 442 | completed |
## d5-affine-slice-vertices-first-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.0455269999999999 | 3.0455269999999999 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 423 | 0 | completed |
| legacy-goranov | 2.2412969999999999 | 2.2412969999999999 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 407 | 0 | completed |
| legacy-bulaev | 0.63381500000000002 | 0.63381500000000002 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 79 | 600 | completed |
| legacy-kalev | 0.31149500000000002 | 0.31149500000000002 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 78 | 302 | completed |
## d5-affine-slice-vertices-last-n96-s1462709420160312484

Points 96, true vertices 8

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.9175070000000001 | 2.9175070000000001 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 417 | 0 | completed |
| legacy-goranov | 3.7120989999999998 | 3.7120989999999998 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 128 | 626 | 0 | completed |
| legacy-bulaev | 0.50020699999999996 | 0.50020699999999996 | 0 | 9/8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 65 | 591 | completed |
| legacy-kalev | 0.30870199999999998 | 0.30870199999999998 | 0 | 8/8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 86 | 441 | completed |
## d5-ill-conditioned-simplex-shuffled-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 2.9856029999999998 | 2.9856029999999998 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 432 | 0 | completed |
| legacy-goranov | 6.1003429999999996 | 6.1003429999999996 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 789 | 0 | completed |
| legacy-bulaev | 0.17921400000000001 | 0.17921400000000001 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 18 | 185 | completed |
| legacy-kalev | 0.12878899999999999 | 0.12878899999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 29 | 175 | completed |
## d5-ill-conditioned-simplex-vertices-first-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.2976559999999999 | 3.2976559999999999 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 430 | 0 | completed |
| legacy-goranov | 5.836481 | 5.836481 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 784 | 0 | completed |
| legacy-bulaev | 0.099664000000000003 | 0.099664000000000003 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 96 | completed |
| legacy-kalev | 0.087303000000000006 | 0.087303000000000006 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 16 | 96 | completed |
## d5-ill-conditioned-simplex-vertices-last-n96-s18359567283412795821

Points 96, true vertices 6

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 3.4365730000000001 | 3.4365730000000001 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 437 | 0 | completed |
| legacy-goranov | 5.8144109999999998 | 5.8144109999999998 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 798 | 0 | completed |
| legacy-bulaev | 0.46815000000000001 | 0.46815000000000001 | 0 | 12/6 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 57 | 540 | completed |
| legacy-kalev | 0.19178500000000001 | 0.19178500000000001 | 0 | 6/6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 47 | 358 | completed |
## d6-simplex-shuffled-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.7581910000000001 | 4.7581910000000001 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 685 | 0 | completed |
| legacy-goranov | 7.3412249999999997 | 7.3412249999999997 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 153 | 1071 | 0 | completed |
| legacy-bulaev | 0.21441499999999999 | 0.21441499999999999 | 0 | 8/7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 21 | 190 | completed |
| legacy-kalev | 0.210923 | 0.210923 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 70 | 190 | completed |
## d6-simplex-vertices-first-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.3072879999999998 | 5.3072879999999998 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 683 | 0 | completed |
| legacy-goranov | 4.3550630000000004 | 4.3550630000000004 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 115 | 769 | 0 | completed |
| legacy-bulaev | 0.129278 | 0.129278 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
| legacy-kalev | 0.138706 | 0.138706 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 49 | 96 | completed |
## d6-simplex-vertices-last-n96-s12766959495551381936

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.8343889999999998 | 4.8343889999999998 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 695 | 0 | completed |
| legacy-goranov | 9.9737770000000001 | 9.9737770000000001 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 175 | 1299 | 0 | completed |
| legacy-bulaev | 0.36429600000000001 | 0.36429600000000001 | 0 | 8/7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 28 | 274 | completed |
| legacy-kalev | 0.24521499999999999 | 0.24521499999999999 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 77 | 274 | completed |
## d6-cube-shuffled-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.5964240000000007 | 8.5964240000000007 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 905 | 0 | completed |
| legacy-goranov | 12.537395 | 12.537395 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1545 | 0 | completed |
| legacy-bulaev | 5.7089489999999996 | 5.7089489999999996 | 0 | 65/64 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 524 | 2153 | completed |
| legacy-kalev | 4.293323 | 4.293323 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 122 | 1246 | 2148 | completed |
## d6-cube-vertices-first-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 9.0103779999999993 | 9.0103779999999993 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 927 | 0 | completed |
| legacy-goranov | 10.381373999999999 | 10.381373999999999 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 1423 | 0 | completed |
| legacy-bulaev | 7.5924459999999998 | 7.5924459999999998 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 76 | 703 | 2038 | completed |
| legacy-kalev | 4.0380510000000003 | 4.0380510000000003 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 142 | 1219 | 1969 | completed |
## d6-cube-vertices-last-n96-s11645396874986734801

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 9.0844799999999992 | 9.0844799999999992 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 912 | 0 | completed |
| legacy-goranov | 18.754304000000001 | 18.754304000000001 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1734 | 0 | completed |
| legacy-bulaev | 4.481897 | 4.481897 | 0 | 66/64 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 353 | 1844 | completed |
| legacy-kalev | 3.8841890000000001 | 3.8841890000000001 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 106 | 1103 | 1746 | completed |
## d6-crosspolytope-shuffled-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.2912910000000002 | 6.2912910000000002 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 686 | 0 | completed |
| legacy-goranov | 13.958818000000001 | 13.958818000000001 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1480 | 0 | completed |
| legacy-bulaev | 0.66831700000000005 | 0.66831700000000005 | 0 | 14/12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 63 | 406 | completed |
| legacy-kalev | 0.651555 | 0.651555 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 158 | 352 | completed |
## d6-crosspolytope-vertices-first-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.5612300000000001 | 6.5612300000000001 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 678 | 0 | completed |
| legacy-goranov | 14.039694000000001 | 14.039694000000001 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 0.80178499999999997 | 0.80178499999999997 | 0 | 13/12 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 77 | 410 | completed |
| legacy-kalev | 0.56914200000000004 | 0.56914200000000004 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 160 | 360 | completed |
## d6-crosspolytope-vertices-last-n96-s17343170851830509340

Points 96, true vertices 12

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.9410340000000001 | 5.9410340000000001 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 666 | 0 | completed |
| legacy-goranov | 13.891909 | 13.891909 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 1464 | 0 | completed |
| legacy-bulaev | 0.71769499999999997 | 0.71769499999999997 | 0 | 13/12 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 77 | 410 | completed |
| legacy-kalev | 0.42415000000000003 | 0.42415000000000003 | 0 | 12/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 160 | 360 | completed |
## d6-sphere-shuffled-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.3016940000000004 | 7.3016940000000004 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 10.837372999999999 | 10.837372999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1102 | 0 | completed |
| legacy-bulaev | 1.2697259999999999 | 1.2697259999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 452 | completed |
| legacy-kalev | 1.120125 | 1.120125 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 343 | 455 | completed |
## d6-sphere-vertices-first-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.2581089999999993 | 8.2581089999999993 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 723 | 0 | completed |
| legacy-goranov | 10.633504 | 10.633504 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.3547940000000001 | 1.3547940000000001 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
| legacy-kalev | 1.3164499999999999 | 1.3164499999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 343 | 456 | completed |
## d6-sphere-vertices-last-n96-s17846297093735930575

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.938307 | 6.938307 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 721 | 0 | completed |
| legacy-goranov | 11.033906999999999 | 11.033906999999999 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 1087 | 0 | completed |
| legacy-bulaev | 1.2878860000000001 | 1.2878860000000001 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 130 | 457 | completed |
| legacy-kalev | 0.96186300000000002 | 0.96186300000000002 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 343 | 456 | completed |
## d6-affine-slice-shuffled-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.8616929999999998 | 5.8616929999999998 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 593 | 0 | completed |
| legacy-goranov | 6.6499990000000002 | 6.6499990000000002 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138 | 823 | 0 | completed |
| legacy-bulaev | 1.3431999999999999 | 1.3431999999999999 | 0 | 20/16 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 117 | 946 | completed |
| legacy-kalev | 0.70491400000000004 | 0.70491400000000004 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 36 | 213 | 799 | completed |
## d6-affine-slice-vertices-first-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.9489260000000002 | 5.9489260000000002 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 536 | 0 | completed |
| legacy-goranov | 3.962342 | 3.962342 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 105 | 677 | 0 | completed |
| legacy-bulaev | 2.5638269999999999 | 2.5638269999999999 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 36 | 199 | 1069 | completed |
| legacy-kalev | 0.97017399999999998 | 0.97017399999999998 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 48 | 262 | 917 | completed |
## d6-affine-slice-vertices-last-n96-s4366150705268720615

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.0491520000000003 | 5.0491520000000003 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 537 | 0 | completed |
| legacy-goranov | 10.744482 | 10.744482 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 166 | 1097 | 0 | completed |
| legacy-bulaev | 1.4451689999999999 | 1.4451689999999999 | 0 | 17/16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 131 | 1092 | completed |
| legacy-kalev | 0.83474999999999999 | 0.83474999999999999 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 41 | 265 | 1175 | completed |
## d6-ill-conditioned-simplex-shuffled-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 4.945157 | 4.945157 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 499 | 0 | completed |
| legacy-goranov | 8.8100699999999996 | 8.8100699999999996 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 911 | 0 | completed |
| legacy-bulaev | 0.22761500000000001 | 0.22761500000000001 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 14 | 157 | completed |
| legacy-kalev | 0.182148 | 0.182148 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 26 | 157 | completed |
## d6-ill-conditioned-simplex-vertices-first-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.2753709999999998 | 5.2753709999999998 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 498 | 0 | completed |
| legacy-goranov | 8.2694930000000006 | 8.2694930000000006 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 176 | 899 | 0 | completed |
| legacy-bulaev | 0.15449099999999999 | 0.15449099999999999 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 7 | 96 | completed |
| legacy-kalev | 0.114052 | 0.114052 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 19 | 96 | completed |
## d6-ill-conditioned-simplex-vertices-last-n96-s4776858741600751901

Points 96, true vertices 7

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.4113530000000001 | 5.4113530000000001 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 509 | 0 | completed |
| legacy-goranov | 9.3744630000000004 | 9.3744630000000004 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 183 | 912 | 0 | completed |
| legacy-bulaev | 0.67627999999999999 | 0.67627999999999999 | 0 | 12/7 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 50 | 418 | completed |
| legacy-kalev | 0.39830900000000002 | 0.39830900000000002 | 0 | 7/7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 92 | 418 | completed |
## d8-simplex-shuffled-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 11.376901 | 11.376901 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 913 | 0 | completed |
| legacy-goranov | 16.132997 | 16.132997 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1429 | 0 | completed |
| legacy-bulaev | 0.59686899999999998 | 0.59686899999999998 | 0 | 10/9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 37 | 247 | completed |
| legacy-kalev | 0.359128 | 0.359128 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 118 | 247 | completed |
## d8-simplex-vertices-first-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 10.886051999999999 | 10.886051999999999 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 881 | 0 | completed |
| legacy-goranov | 6.040279 | 6.040279 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 920 | 0 | completed |
| legacy-bulaev | 0.22670699999999999 | 0.22670699999999999 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
| legacy-kalev | 0.23033799999999999 | 0.23033799999999999 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 81 | 96 | completed |
## d8-simplex-vertices-last-n96-s17522283428016285168

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 9.8428229999999992 | 9.8428229999999992 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 880 | 0 | completed |
| legacy-goranov | 25.860510999999999 | 25.860510999999999 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 165 | 1823 | 0 | completed |
| legacy-bulaev | 0.90103100000000003 | 0.90103100000000003 | 0 | 10/9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 56 | 405 | completed |
| legacy-kalev | 0.53694399999999998 | 0.53694399999999998 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 137 | 405 | completed |
## d8-cube-shuffled-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 111.204206 | 111.204206 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3714 | 0 | completed |
| legacy-goranov | 186.99785499999999 | 186.99785499999999 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 514 | 7483 | 0 | completed |
| legacy-bulaev | 125.95419200000001 | 125.95419200000001 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 233 | 3589 | 1825 | completed |
| legacy-kalev | 41.328192999999999 | 41.328192999999999 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 493 | 7548 | 1825 | completed |
## d8-cube-vertices-first-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 132.20693 | 132.20693 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 256.69849399999998 | 256.69849399999998 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 512 | 7737 | 0 | completed |
| legacy-bulaev | 163.62504300000001 | 163.62504300000001 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 253 | 3432 | 1560 | completed |
| legacy-kalev | 33.914681999999999 | 33.914681999999999 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 509 | 5652 | 1560 | completed |
## d8-cube-vertices-last-n264-s8062173139755606141

Points 264, true vertices 256

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 100.58599700000001 | 100.58599700000001 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 264 | 3317 | 0 | completed |
| legacy-goranov | 253.94518500000001 | 253.94518500000001 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 519 | 7956 | 0 | completed |
| legacy-bulaev | 114.184151 | 114.184151 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 224 | 3064 | 1560 | completed |
| legacy-kalev | 34.750061000000002 | 34.750061000000002 | 0 | 256/256 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 491 | 6147 | 1564 | completed |
## d8-crosspolytope-shuffled-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.8208959999999994 | 8.8208959999999994 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 876 | 0 | completed |
| legacy-goranov | 19.641227000000001 | 19.641227000000001 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1761 | 0 | completed |
| legacy-bulaev | 1.1146780000000001 | 1.1146780000000001 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 117 | 538 | completed |
| legacy-kalev | 0.79389299999999996 | 0.79389299999999996 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | 285 | 538 | completed |
## d8-crosspolytope-vertices-first-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.5716999999999999 | 8.5716999999999999 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 865 | 0 | completed |
| legacy-goranov | 16.904121 | 16.904121 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1746 | 0 | completed |
| legacy-bulaev | 1.01187 | 1.01187 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 99 | 452 | completed |
| legacy-kalev | 1.0312159999999999 | 1.0312159999999999 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | 303 | 605 | completed |
## d8-crosspolytope-vertices-last-n96-s5762104500518955997

Points 96, true vertices 16

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 7.427759 | 7.427759 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 848 | 0 | completed |
| legacy-goranov | 18.395875 | 18.395875 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 | 1750 | 0 | completed |
| legacy-bulaev | 0.88231300000000001 | 0.88231300000000001 | 0 | 19/16 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 99 | 452 | completed |
| legacy-kalev | 0.848719 | 0.848719 | 0 | 16/16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | 303 | 605 | completed |
## d8-sphere-shuffled-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 9.6381870000000003 | 9.6381870000000003 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 953 | 0 | completed |
| legacy-goranov | 15.21702 | 15.21702 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 1.2017 | 1.2017 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
| legacy-kalev | 1.415975 | 1.415975 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45 | 404 | 584 | completed |
## d8-sphere-vertices-first-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 12.410771 | 12.410771 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 960 | 0 | completed |
| legacy-goranov | 16.186007 | 16.186007 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1385 | 0 | completed |
| legacy-bulaev | 1.316241 | 1.316241 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
| legacy-kalev | 1.550421 | 1.550421 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45 | 404 | 585 | completed |
## d8-sphere-vertices-last-n96-s4209723871738870689

Points 96, true vertices 32

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 8.358822 | 8.358822 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 947 | 0 | completed |
| legacy-goranov | 13.774504 | 13.774504 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170 | 1384 | 0 | completed |
| legacy-bulaev | 1.15784 | 1.15784 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 126 | 524 | completed |
| legacy-kalev | 1.65239 | 1.65239 | 0 | 32/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45 | 404 | 585 | completed |
## d8-affine-slice-shuffled-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 11.048295 | 11.048295 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 991 | 0 | completed |
| legacy-goranov | 14.594099999999999 | 14.594099999999999 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 161 | 1546 | 0 | completed |
| legacy-bulaev | 6.676609 | 6.676609 | 0 | 67/64 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 518 | 1923 | completed |
| legacy-kalev | 3.913592 | 3.913592 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 1267 | 1969 | completed |
## d8-affine-slice-vertices-first-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 13.589492999999999 | 13.589492999999999 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 971 | 0 | completed |
| legacy-goranov | 16.019015 | 16.019015 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 1512 | 0 | completed |
| legacy-bulaev | 9.403378 | 9.403378 | 0 | 66/64 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 83 | 691 | 2079 | completed |
| legacy-kalev | 4.2803329999999997 | 4.2803329999999997 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 146 | 1145 | 1985 | completed |
## d8-affine-slice-vertices-last-n96-s1990762101961607662

Points 96, true vertices 64

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 9.8375149999999998 | 9.8375149999999998 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 969 | 0 | completed |
| legacy-goranov | 20.58081 | 20.58081 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 1826 | 0 | completed |
| legacy-bulaev | 4.2316529999999997 | 4.2316529999999997 | 0 | 67/64 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 341 | 1968 | completed |
| legacy-kalev | 3.4722620000000002 | 3.4722620000000002 | 0 | 64/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 112 | 1119 | 2169 | completed |
## d8-ill-conditioned-simplex-shuffled-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.4981660000000003 | 5.4981660000000003 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 605 | 0 | completed |
| legacy-goranov | 10.506880000000001 | 10.506880000000001 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 178 | 1077 | 0 | completed |
| legacy-bulaev | 0.53862100000000002 | 0.53862100000000002 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 36 | 244 | completed |
| legacy-kalev | 0.26805400000000001 | 0.26805400000000001 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 52 | 244 | completed |
## d8-ill-conditioned-simplex-vertices-first-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 6.1385459999999998 | 6.1385459999999998 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 596 | 0 | completed |
| legacy-goranov | 9.7027900000000002 | 9.7027900000000002 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 1041 | 0 | completed |
| legacy-bulaev | 0.15770300000000001 | 0.15770300000000001 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 96 | completed |
| legacy-kalev | 0.12529599999999999 | 0.12529599999999999 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 25 | 96 | completed |
## d8-ill-conditioned-simplex-vertices-last-n96-s13748575409380017707

Points 96, true vertices 9

| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legacy-shorikov | 5.541957 | 5.541957 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96 | 607 | 0 | completed |
| legacy-goranov | 11.956728 | 11.956728 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 181 | 1056 | 0 | completed |
| legacy-bulaev | 0.96186300000000002 | 0.96186300000000002 | 0 | 14/9 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 77 | 438 | completed |
| legacy-kalev | 0.51759900000000003 | 0.51759900000000003 | 0 | 9/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 140 | 456 | completed |

## Files

- `datasets.csv` and `datasets/*.csv`: generated point sets and ground-truth labels.
- `raw_results.csv`: every measured repetition.
- `summary.csv`: median timing and quality/work aggregates.
