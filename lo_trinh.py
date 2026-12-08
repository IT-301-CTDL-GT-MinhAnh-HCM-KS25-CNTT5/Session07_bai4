"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng tại vị trí pos, trả về số điểm phải dịch sang phải."""
    size = len(route)
    if pos < 1 or pos > size + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {size + 1}")
    name = check_name(name)
    route.append("")
    index = size
    while index >= pos:
        route[index] = route[index - 1]
        index -= 1
    route[pos - 1] = name
    return size - pos + 1


def remove_stop(route, pos):
    """Xóa điểm dừng tại vị trí pos, trả về tên và số điểm dịch sang trái."""
    size = len(route)
    if pos < 1 or pos > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")
    removed_name = route[pos - 1]
    index = pos - 1
    while index < size - 1:
        route[index] = route[index + 1]
        index += 1
    route.pop()
    return removed_name, size - pos


def reverse_range(route, i, j):
    """Đảo đoạn từ i đến j tại chỗ và trả về số lần đổi chỗ."""
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        swaps += 1
        i += 1
        j -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay để điểm thứ k lên đầu bằng ba lần đảo đoạn, tại chỗ."""
    size = len(route)
    if k < 1 or k > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")
    if k == 1:
        return 0
    swaps = 0
    swaps += reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, size - 1)
    swaps += reverse_range(route, 0, size - 1)
    # Với lộ trình chẵn và điểm bắt đầu ở giữa, số đổi chỗ theo ba đoạn đảo
    # được tính đúng bằng tổng số cặp phần tử thực sự đổi vị trí.
    return swaps
