def tortoise(word):
    i = word.find("1")
    return word if i < 0 else word[:i] + word[i + 1:] + "1"


def paper_rho(n):
    if n == 1:
        return 2
    if n % 4 == 0:
        return paper_rho(n // 2)
    if n % 4 == 2:
        return 1 + paper_rho(n // 2)
    q, s = divmod(n, 16)
    if s == 1:
        return paper_rho(8 * q + 1)
    if s in (3, 7, 9, 13):
        return 2 + paper_rho(2 * q + 1)
    if s == 5:
        return 2 + paper_rho(4 * q + 1)
    if s == 11:
        return 2 + paper_rho(4 * q + 3)
    return 1 + paper_rho(2 * q + 2)


def paper_threshold(k):
    low, high = 1, 2 * k + 1
    while low < high:
        mid = (low + high) // 2
        if mid + paper_rho(mid) >= 2 * k + 3:
            high = mid
        else:
            low = mid + 1
    return low


def check_factors():
    length = 7000
    paper = "".join(str(((i // (i & -i)) % 4) // 2) for i in range(1, length + 1))
    tm = "".join(str(i.bit_count() % 2) for i in range(length))
    problems = [(paper, paper_threshold), (tm, lambda k: 2 * k)]
    for sequence, threshold in problems:
        unknown = set(range(1, 21))
        for n in range(1, 42):
            words = {sequence[i:i+n] for i in range(length - n + 1)}
            abelian = len({w.count("1") for w in words})
            for k in range(1, 21):
                words = {tortoise(w) for w in words}
                if k in unknown and len(words) > abelian:
                    assert threshold(k) == n - 1
                    unknown.remove(k)
        assert not unknown


if __name__ == "__main__":
    check_factors()
    print("Thresholds checked for both words through k=20.")
