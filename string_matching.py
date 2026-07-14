naive_comparisons = 0
kmp_comparisons = 0


def naive_search(text, pattern):
    global naive_comparisons
    naive_comparisons = 0
    result = []
    n, m = len(text), len(pattern)
    for i in range(n - m + 1):
        j = 0
        while j < m:
            naive_comparisons += 1
            if text[i + j] != pattern[j]:
                break
            j += 1
        if j == m:
            result.append(i)
    return result


def compute_lps(pattern):
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        lps[i] = j
    return lps


def kmp_search(text, pattern):
    global kmp_comparisons
    kmp_comparisons = 0
    lps = compute_lps(pattern)
    result = []
    i = j = 0
    while i < len(text):
        while j > 0 and text[i] != pattern[j]:
            kmp_comparisons += 1
            j = lps[j - 1]
        kmp_comparisons += 1
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            result.append(i - len(pattern) + 1)
            j = lps[j - 1] if j > 0 else 0
        i += 1
    return result


if __name__ == "__main__":
    text = "AAAAAAABAAAAAAABAAAAA"
    pattern = "AAAAAB"
    naive_matches = naive_search(text, pattern)
    kmp_matches = kmp_search(text, pattern)

    print("Naive matches:", naive_matches)
    print("Naive comparisons:", naive_comparisons)
    print("KMP matches:", kmp_matches)
    print("KMP comparisons:", kmp_comparisons)
    print("KMP uses fewer comparisons:", kmp_comparisons < naive_comparisons)
