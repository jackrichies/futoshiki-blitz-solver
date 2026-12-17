# Futoshiki Blitz Solver

[![make.fun competition](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![make.fun rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/jackrichies/futoshiki-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![make.fun reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/jackrichies/futoshiki-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

A fast Python solver for batches of Futoshiki puzzles (Latin-square grids
with inequality clues), built for the make.fun Futoshiki Blitz bounty.

## How it works

- Every cell keeps its candidate values as a bitmask.
- Longest inequality chains bound each cell before search begins.
- A work queue propagates singleton values through rows and columns and
  pushes inequality bounds through still-empty neighbours.
- Hidden singles (a value with only one home in a row or column) are
  placed as soon as propagation settles.
- Search branches on the cell with the fewest candidates left, breaking
  ties toward the most inequality-linked cell.

## Run

The program reads each `/input/<id>.in` batch and writes the solved grids
to `/output/<id>.out`. With no input files present it reads standard
input and writes standard output, so the brief's sample works by hand:

```sh
python3 main.py < sample.txt
```

## License

MIT — see `LICENSE`.
