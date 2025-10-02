def hanoi_recursive(n, source='A', target='C', aux='B', moves=None):
    """
    Solve Tower of Hanoi recursively.
    Returns list of moves as tuples: (disk_number, from, to)
    Note: we do not explicitly track disk numbers in the recursion;
    disk moved conceptually is the current n in the call.
    """
    if moves is None:
        moves = []
    if n <= 0:
        return moves
    # move n-1 from source to aux
    hanoi_recursive(n-1, source, aux, target, moves)
    # move bottom disk (n) from source to target
    moves.append((n, source, target))
    # move n-1 from aux to target
    hanoi_recursive(n-1, aux, target, source, moves)
    return moves

# Example usage:
if __name__ == "__main__":
    n = 3
    moves = hanoi_recursive(n)
    for disk, frm, to in moves:
        print(f"Move disk {disk} from {frm} -> {to}")
    print("Total moves:", len(moves))