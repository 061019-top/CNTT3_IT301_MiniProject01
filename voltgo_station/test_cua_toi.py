"""Phần 1 (AI-0): bộ kiểm thử đơn vị cho FR-01, FR-02, FR-03 (ctdl.py và lich_sac.py)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0 and q.to_list() == []
    for fn in (q.dequeue, q.peek):
        try:
            fn()
            assert False, "Phải báo IndexError khi hàng đợi rỗng"
        except IndexError as err:
            assert str(err) == "hàng đợi rỗng"

    q.enqueue("A")
    assert q.head is q.tail and q.size() == 1
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.is_empty() and q.size() == 0

    q.enqueue("B")
    q.enqueue("C")
    assert q.head.value == "B" and q.tail.value == "C" and q.size() == 2
    assert q.to_list() == ["B", "C"]


def test_queue_roi_hang_cac_vi_tri_bien():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.head is None and q.tail is None and q.size() == 0

    for x in ["A", "B", "C", "B", "D"]:
        q.enqueue(x)
    # Rời ở đầu
    assert q.roi_hang("A") is True
    assert q.head.value == "B" and q.size() == 4 and q.to_list() == ["B", "C", "B", "D"]
    # Rời ở cuối (cập nhật tail)
    assert q.roi_hang("D") is True
    assert q.tail.value == "B" and q.tail.next is None and q.size() == 3
    # Rời phần tử trùng đầu tiên ở đầu/giữa, giữ phần tử trùng sau
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C", "B"] and q.head.value == "C" and q.tail.value == "B"
    # Không có
    assert q.roi_hang("Z") is False
    assert q.size() == 2 and q.to_list() == ["C", "B"]


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    for fn in (s.pop, s.peek):
        try:
            fn()
            assert False, "Phải báo IndexError khi ngăn xếp rỗng"
        except IndexError as err:
            assert str(err) == "ngăn xếp rỗng"

    s.push(10)
    assert s.peek() == 10 and s.size() == 1 and not s.is_empty()
    assert s.pop() == 10
    assert s.head is None and s.is_empty() and s.size() == 0

    for v in [1, 2, 3]:
        s.push(v)
    assert s.size() == 3 and s.peek() == 3
    s.clear()
    assert s.head is None and s.is_empty() and s.size() == 0
    s.push(99)
    assert s.pop() == 99 and s.is_empty()


def test_lich_sac_rong_va_trung_bien_so():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng biển số"
    except ValueError as err:
        assert str(err) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == [] and lich.hoan_tac() is None


def test_lich_sac_huy_dau_cuoi_va_hoan_tac_lam_lai():
    lich = LichSac()
    for bs in ["51K-101.01", "51K-102.02", "51K-103.03"]:
        lich.dat_lich(bs)

    # Huỷ ở cuối rồi huỷ ở đầu
    assert lich.huy_lich("51K-103.03") is True
    assert lich.huy_lich("51K-101.01") is True
    assert lich.ds_lich == ["51K-102.02"]

    # Hoàn tác theo đúng thứ tự ngược lại
    assert lich.hoan_tac() == "51K-101.01"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02"]
    assert lich.hoan_tac() == "51K-103.03"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02", "51K-103.03"]

    # Làm lại hai lần
    assert lich.lam_lai() == "51K-103.03"
    assert lich.lam_lai() == "51K-101.01"
    assert lich.ds_lich == ["51K-102.02"]
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại không xoá ngăn xếp làm lại
    assert lich.huy_lich("51K-999.99") is False
    try:
        lich.dat_lich("51K-111.11")
        assert False
    except ValueError:
        pass

    # Thao tác mới thành công phải xoá ngăn xếp làm lại
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
