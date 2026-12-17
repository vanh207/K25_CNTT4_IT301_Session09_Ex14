"""Tìm đỉnh số đơn trong từng khung k phút để điều phối nhân sự kho Tiki."""


from collections import deque
import sys


def window_max_v1(orders, k):
    """
    Giải pháp 1 - duyệt từng khung và tìm lớn nhất.
    Độ phức tạp: thời gian O(n*k), bộ nhớ phụ O(n) cho kết quả.
    k <= 0 hoặc k > len(orders) trả list rỗng.
    """
    if k <= 0 or k > len(orders):
        return []

    result = []
    for start in range(len(orders) - k + 1):
        peak = orders[start]
        for index in range(start + 1, start + k):
            if orders[index] > peak:
                peak = orders[index]
        result.append(peak)
    return result


def window_max_v2(orders, k):
    """
    Giải pháp 2 - deque đơn điệu lưu các chỉ số có khả năng làm đỉnh.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(k+n) cho deque và kết quả.
    k <= 0 hoặc k > len(orders) trả list rỗng.
    """
    if k <= 0 or k > len(orders):
        return []

    candidates = deque()
    result = []

    for index, value in enumerate(orders):
        while candidates and orders[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)

        left = index - k + 1
        if candidates[0] < left:
            candidates.popleft()

        if left >= 0:
            result.append(orders[candidates[0]])

    return result


def peak_message(orders, k):
    """
    Thông báo đỉnh cao/thấp và khung bắt đầu đỉnh cao nhất.
    Dùng giải pháp deque O(n) đã chọn.
    """
    if k <= 0:
        return "Độ dài khung phải lớn hơn 0."
    if k > len(orders):
        return f"Chưa đủ dữ liệu cho khung {k} phút."

    peaks = window_max_v2(orders, k)
    highest = max(peaks)
    lowest = min(peaks)
    start = peaks.index(highest)
    return (
        f"Khung {k} phút: đỉnh cao nhất {highest} đơn "
        f"(khung bắt đầu phút {start}), đỉnh thấp nhất {lowest} đơn."
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    minutes = [12, 30, 25, 8, 41, 19, 7, 33, 33, 10]
    print(window_max_v2(minutes, 3))
    print(peak_message(minutes, 3))
    print(peak_message(minutes, 1))
    print(peak_message(minutes, 11))
    print(peak_message(minutes, 0))
    day = [(m * 37) % 211 for m in range(24 * 60 * 30)]
    print(peak_message(day, 600))
