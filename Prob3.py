import random

PESO = "₱"

def read_six(lo=1, hi=60):
    nums = set()
    while len(nums) < 6:
        s = input(f"Enter number #{len(nums)+1} ({lo}-{hi}, unique): ").strip()
        if not s.isdigit():
            print("Invalid input. Enter an integer.")
            continue
        v = int(s)
        if not (lo <= v <= hi):
            print(f"Out of range. Choose {lo}-{hi}.")
            continue
        if v in nums:
            print("Duplicate. Pick another.")
            continue
        nums.add(v)
    return nums

def main():
    print("=== Lottery 6/60 ===")
    winning = set(random.sample(range(1, 61), 6))
    player  = read_six()

    hits = sorted(winning & player)
    count = len(hits)
    prize = 1_000_000 if count == 6 else 1_000 * count

    print(f"\nWinning Numbers: {sorted(winning)}")
    print(f"Your Numbers   : {sorted(player)}")
    print(f"Matches ({count}): {hits}")
    print(f"Prize: {PESO}{prize:,}")

if __name__ == "__main__":
    main()
