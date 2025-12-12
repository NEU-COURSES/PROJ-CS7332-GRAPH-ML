# FREEBASE_BOOK Dataset

A BOOK-centric subgraph extracted from HGB Freebase for GTN evaluation. Trimmed to be IMDB-like in scale.

## Quick Start

```bash
# Convert from HGB format (requires hgb_temp/NC/data/Freebase)
python convert_freebase_book.py

# Train GTN
python ../main.py --model GTN --dataset FREEBASE_BOOK --data_path ../data --epoch 100 --num_layers 2 --num_channels 2 --lr 0.01
```

## Processing Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        HGB Freebase (Original)                              │
│  Location: hgb_temp/NC/data/Freebase/                                       │
│  Files: node.dat, link.dat, label.dat, label.dat.test                       │
│  Stats: 180K+ nodes, 8 node types, 36 edge types, 8 classes                 │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
                        convert_freebase_book.py
                                     │
        ┌────────────────────────────┼────────────────────────────┐
        ▼                            ▼                            ▼
┌───────────────────┐  ┌─────────────────────────┐  ┌─────────────────────────┐
│ [1] Load nodes    │  │ [2] Filter classes      │  │ [3] Filter books        │
│                   │  │                         │  │                         │
│ node.dat →        │  │ Keep top 3 classes:     │  │ TF-IDF from book names  │
│ 180K+ nodes       │  │ 1→0, 2→1, 4→2           │  │ Remove books w/o features│
│ 8 node types      │  │ ~5K labeled books       │  │ Reduce 2000→1256 dim    │
└───────────────────┘  └─────────────────────────┘  └─────────────────────────┘
        │                            │                            │
        └────────────────────────────┼────────────────────────────┘
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ [4] Load edges & find connected nodes                                       │
│     Keep only: PEOPLE → BOOK (edge 14), BOOK → ORG (edge 4)                 │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ [5] Create unified node mapping: [BOOK: 0-4782] [PEOPLE] [ORG: ...-15704]   │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
        ┌────────────────────────────┼────────────────────────────┐
        ▼                            ▼                            ▼
┌───────────────────┐  ┌─────────────────────────┐  ┌─────────────────────────┐
│ [6] Edge matrices │  │ [7] Node features       │  │ [8] Labels              │
│ 4 types:          │  │ BOOK: TF-IDF (1256-dim) │  │ 2:1 train:val split     │
│ BP, PB, BO, OB    │  │ PEOPLE/ORG: avg of books│  │ 970 / 485 / 3,328       │
└───────────────────┘  └─────────────────────────┘  └─────────────────────────┘
                                     │
                                     ▼
                          data/FREEBASE_BOOK/
                   edges.pkl, node_features.pkl, labels.pkl
```

## Dataset Statistics

| Property | FREEBASE_BOOK | IMDB | DBLP |
|----------|---------------|------|------|
| Total nodes | 15,705 | 12,772 | 18,405 |
| Target nodes | 4,783 (BOOK) | 4,658 | 4,057 |
| Edge types | 4 | 4 | 4 |
| Feature dim | 1,256 | 1,256 | 334 |
| Classes | 3 | 3 | 4 |
| Train | 970 | 300 | 800 |
| Val | 485 | 300 | 400 |
| Test | 3,328 | 2,339 | 2,857 |

## Schema

```
Node Types (unified ID space):
  BOOK:   0 - 4,782    (4,783 nodes) - target
  PEOPLE: 4,783 - ...
  ORG:    ... - 15,704

Edge Types (like IMDB/DBLP):
  0: BP (BOOK -> PEOPLE)   10,449 edges
  1: PB (PEOPLE -> BOOK)   10,449 edges  = BP.T
  2: BO (BOOK -> ORG)       3,396 edges
  3: OB (ORG -> BOOK)       3,396 edges  = BO.T
```

## Node Features

- **1,256-dim TF-IDF** from book names (top features by variance)
- Books with no features removed
- PEOPLE/ORG features propagated from connected books via averaging
- Sparsity: 99.87% (comparable to IMDB's 99.57%)

## Labels (3 book categories)

| Class | Category | Samples | % |
|-------|----------|---------|---|
| 0 | book_character/subject | 2,493 | 52.1% |
| 1 | publication/published_work | 1,476 | 30.9% |
| 2 | magazine/issue/genre | 814 | 17.0% |

Note: Remapped from original HGB classes (1, 2, 4) → (0, 1, 2)

## Files

```
data/
└── FREEBASE_BOOK/
    ├── edges.pkl          # [BP, PB, BO, OB] sparse matrices
    ├── node_features.pkl  # (15705, 1256) float32
    └── labels.pkl         # [train, val, test] arrays

extension/
├── convert_freebase_book.py  # Conversion script (IMDB-like)
└── README.md
```

## Source

Extracted from [HGB (Heterogeneous Graph Benchmark)](https://github.com/THUDM/HGB) Freebase dataset.

## Known Issue: cuSPARSE SpGEMM

This dataset has hub nodes with high connectivity (max ~1100 connections per node vs IMDB's max ~53). This can trigger `CUSPARSE_STATUS_INSUFFICIENT_RESOURCES` error when running with `num_layers >= 3` on GPU due to cuSPARSE's 32-bit integer limitation for intermediate products.

**Workaround**: Use `num_layers=1` or `num_layers=2`, or run sparse operations on CPU.
