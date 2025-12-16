
from typing import List, Tuple

NEIGHBORS = [(-1,-1), (-1,0), (-1,1),
             ( 0,-1),         ( 0,1),
             ( 1,-1), ( 1,0), ( 1,1)]

def read_grid(filename: str) -> List[List[str]]:
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f if line.strip() != ""]
    return [list(line) for line in lines]

def count_adjacent_at(grid: List[List[str]], r: int, c: int) -> int:
    rows = len(grid)
    cols = len(grid[0])
    cnt = 0
    for dr, dc in NEIGHBORS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '@':
            cnt += 1
    return cnt

def remove_all_accessible(grid: List[List[str]], verbose: bool=False) -> int:

    rows = len(grid)
    cols = len(grid[0]) if rows>0 else 0
    total_removed = 0
    iteration = 0

    while True:
        to_remove: List[Tuple[int,int]] = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != '@':
                    continue
                if count_adjacent_at(grid, r, c) < 4:
                    to_remove.append((r, c))

        if not to_remove:
            break

        iteration += 1
        if verbose:
            print(f"Iteration {iteration}: removing {len(to_remove)} rolls")


        for r, c in to_remove:
            grid[r][c] = '.'

        total_removed += len(to_remove)

    return total_removed

def print_grid(grid: List[List[str]]):
    for row in grid:
        print(''.join(row))

def main():
    grid = read_grid('input.txt')

    total = remove_all_accessible(grid, verbose=True)
    print("Total rolls removed:", total)


if __name__ == "__main__":
    main()
