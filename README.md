# League Table Manager

A small Python program that reads football match results and builds a league table.

## What it does

- Reads matches like `Arsenal 2 - 1 Chelsea`
- Gives 3 points for a win, 1 for a draw, and 0 for a loss
- Prints the teams sorted from highest points to lowest

## How to run it

```
python league_table_manager.py
```

Type one match per line, then press Enter on an empty line to see the table.

## Example

Input:

```
Arsenal 2 - 1 Chelsea
Chelsea 1 - 1 Arsenal
Arsenal 0 - 3 Spurs
```

Output:

```
Arsenal: 4
Spurs: 3
Chelsea: 1
```

## What I learned

Functions, dictionaries, loops, and sorting with `sorted()`.