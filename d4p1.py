from typing import List, Tuple

NEIGHBORS: List[Tuple[int,int]] = [
    (-1,-1), (-1,0), (-1,1),
    ( 0,-1),         ( 0,1),
    ( 1,-1), ( 1,0), ( 1,1),
]

def read_grid(filename: str) -> List[str]:
    with open(filename, 'r') as f:

        lines = [line.rstrip('\n') for line in f if line.strip() != ""]
    return lines

def count_accessible_and_annotate(grid: List[str], mark_char: str = 'x') -> Tuple[int, List[str]]:
    rows = len(grid)
    if rows == 0:
        return 0, []

    cols = len(grid[0])
    # convert to list of lists so we can modify for annotation
    ann = [list(row) for row in grid]
    accessible_count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '@':
                continue
            # count adjacent '@'
            adj = 0
            for dr, dc in NEIGHBORS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '@':
                    adj += 1
            if adj < 4:
                accessible_count += 1
                ann[r][c] = mark_char

    annotated = ["".join(row) for row in ann]
    return accessible_count, annotated

def main():
    grid = read_grid('input.txt')
    count, annotated = count_accessible_and_annotate(grid)
    print("Accessible rolls:", count)
    print()
    print("Annotated grid (accessible marked with 'x'):")
    for line in annotated:
        print(line)

if __name__ == "__main__":
    main()
