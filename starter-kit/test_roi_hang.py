"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("May A")
    q.enqueue("May B")
    q.enqueue("May C")

    result = q.roi_hang("May C")

    assert result == True
    assert q.tail.value == "May B"
    assert q.tail.next is None

    print("Test máy cuối hàng: PASS")


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("May A")
    q.enqueue("May B")
    result = q.roi_hang("May A")

    assert result == "May A"
    assert q.head.value == "May B"

    print("Test máy đầu hàng: PASS")
