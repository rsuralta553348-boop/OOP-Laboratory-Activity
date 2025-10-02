
def clean(name: str) -> list:
    
    return [c.lower() for c in name if c != " "]

def remaining_count(n1: str, n2: str) -> int:
    a = clean(n1)
    b = clean(n2)
    
    i = 0
    while i < len(a):
        ch = a[i]
        if ch in b:
            a.pop(i)
            b.remove(ch)
        else:
            i += 1
    return len(a) + len(b)

def flames(count: int) -> str:
    if count == 0:
        return "Not compatible! Single forever </3"
    f = ["F","L","A","M","E","S"]
    idx = 0
    while len(f) > 1:
        idx = (idx + count - 1) % len(f)
        f.pop(idx)
    return {"F":"Friendship","L":"Love","A":"Affection","M":"Marriage","E":"Enemy","S":"Sibling"}[f[0]]

def main():
    print("=== FLAMES ===")
    n1 = input("Enter Name 1: ").strip()
    n2 = input("Enter Name 2: ").strip()
    c = remaining_count(n1, n2)
    print("Result:", flames(c))

if __name__ == "__main__":
    main()
