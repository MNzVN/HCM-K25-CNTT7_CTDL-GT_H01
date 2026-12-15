"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    queue = LinkedQueue()

    queue.enqueue("BN001")
    queue.enqueue("BN002")
    queue.enqueue("BN003")

    result = queue.roi_hang("BN003")

    assert result == True
    assert queue.to_list() == ["BN001", "BN002"]

    queue.enqueue("BN004")

    assert queue.to_list() == ["BN001", "BN002", "BN004"]



def test_roi_benh_nhan_dau_hang():
    queue = LinkedQueue()

    queue.enqueue("BN001")
    queue.enqueue("BN002")

    result = queue.roi_hang("BN001")

    assert result == True
    assert queue.dequeue() == "BN002"
    assert queue.size() == 0
