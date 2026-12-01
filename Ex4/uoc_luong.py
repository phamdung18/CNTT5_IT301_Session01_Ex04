import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def halvings(n):
    count = 0
    while n > 1:
        n //= 2
        count += 1
    return count


def normalize(complexity):
    if not isinstance(complexity, str):
        return None
    value = "".join(complexity.strip().split()).replace("²", "^2").lower()
    forms = {
        "o(1)": "O(1)",
        "o(logn)": "O(log n)",
        "o(n)": "O(n)",
        "o(nlogn)": "O(n log n)",
        "o(n^2)": "O(n^2)",
    }
    return forms.get(value)


def estimate_steps(complexity, n):
    normalized = normalize(complexity)
    if normalized is None or n <= 0:
        return None
    if normalized == "O(1)":
        return 1
    if normalized == "O(log n)":
        return max(1, halvings(n))
    if normalized == "O(n)":
        return n
    if normalized == "O(n log n)":
        return max(1, n * halvings(n))
    return n * n


def growth_ratio(complexity, n1, n2):
    first = estimate_steps(complexity, n1)
    second = estimate_steps(complexity, n2)
    if first is None or second is None:
        return None
    return round(second / first, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    normalized = normalize(complexity)
    if normalized is None:
        original = complexity.strip() if isinstance(complexity, str) else str(complexity)
        return f"Không hỗ trợ độ phức tạp {original}."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."
    needed = estimate_steps(normalized, n)
    allowed = steps_per_second * seconds
    if needed <= allowed:
        return f"Kịp: cần khoảng {needed} bước, khung giờ cho phép {allowed} bước."
    return f"Không kịp: cần khoảng {needed} bước, vượt {needed - allowed} bước."


if __name__ == "__main__":
    n = 1_000_000
    print(f"O(1)       n = 1.000.000: {estimate_steps('O(1)', n)}")
    print(f"O(log n)   n = 1.000.000: {estimate_steps('O(log n)', n)}")
    print(f"O(n)       n = 1.000.000: {estimate_steps('O(n)', n)}")
    print(f"O(n log n) n = 1.000.000: {estimate_steps('O(n log n)', n)}")
    print(f"O(n^2)     n = 1.000.000: {estimate_steps('O(n^2)', n)}")
    print(f"Tăng khi n từ 1.000 lên 10.000, O(n^2): {growth_ratio('O(n^2)', 1000, 10000)}")
    print(f"Tăng khi n từ 1.000 lên 10.000, O(log n): {growth_ratio('O(log n)', 1000, 10000)}")
    print(f"O(n log n) với n = 1: {estimate_steps('O(n log n)', 1)}")
    print(fits_window("O(n log n)", 2_000_000, 10_000_000, 7200))
    print(fits_window("O(n^2)", 2_000_000, 10_000_000, 7200))
    print(fits_window("O(2^n)", 100, 1, 1))
    print(fits_window("O(n)", 0, 1, 1))
