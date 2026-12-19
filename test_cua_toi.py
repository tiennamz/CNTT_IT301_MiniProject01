"""Bộ test tự viết cho Phần 1 (FR-01 – FR-03): tập trung vào các trường hợp biên."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("A") is False

    # Lấy phần tử ở hàng rỗng phải báo IndexError
    try:
        q.dequeue()
        assert False, "dequeue trên hàng rỗng phải báo IndexError"
    except IndexError as e:
        assert "hàng đợi rỗng" in str(e)

    try:
        q.peek()
        assert False, "peek trên hàng rỗng phải báo IndexError"
    except IndexError as e:
        assert "hàng đợi rỗng" in str(e)

    # Thêm 1 phần tử, lấy hết rồi thêm lại
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2


def test_queue_roi_hang_cac_vi_tri():
    # Xoá phần tử duy nhất
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None
    q.enqueue("Z")
    assert q.to_list() == ["Z"]

    # Xoá đầu, cuối, giữa và phần tử trùng lặp
    q = LinkedQueue()
    for x in ["A", "B", "C", "B", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True          # đầu
    assert q.to_list() == ["B", "C", "B", "D"]
    assert q.roi_hang("D") is True          # cuối
    assert q.to_list() == ["B", "C", "B"]
    assert q.size() == 3

    # Thêm mới sau khi xoá cuối để kiểm tra tail được cập nhật đúng
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "B", "E"]
    assert q.roi_hang("B") is True          # chỉ xoá node đầu tiên có giá trị "B"
    assert q.to_list() == ["C", "B", "E"]
    assert q.roi_hang("KHONG_CO") is False
    assert q.size() == 3


def test_stack_rong_clear_va_ngoai_le():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    try:
        s.pop()
        assert False, "pop trên ngăn xếp rỗng phải báo IndexError"
    except IndexError as e:
        assert "ngăn xếp rỗng" in str(e)

    try:
        s.peek()
        assert False, "peek trên ngăn xếp rỗng phải báo IndexError"
    except IndexError as e:
        assert "ngăn xếp rỗng" in str(e)

    s.push(10)
    assert s.pop() == 10
    assert s.is_empty() is True
    assert s.size() == 0

    s.push(1)
    s.push(2)
    s.push(3)
    assert s.size() == 3
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    try:
        s.pop()
        assert False, "pop sau clear phải báo IndexError"
    except IndexError:
        pass


def test_lich_sac_rong_va_trung_lap():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "đặt trùng biển số phải báo ValueError"
    except ValueError as e:
        assert "Xe đã có lịch sạc" in str(e)
    assert lich.ds_lich == ["51K-111.11"]

    # Hoàn tác đúng 1 lần (lần đặt trùng không được ghi vào lịch sử)
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_sac_huy_nhieu_vi_tri_va_hoan_tac_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    assert lich.huy_lich("51K-333.33") is True   # cuối
    assert lich.huy_lich("51K-111.11") is True   # đầu
    assert lich.huy_lich("51K-222.22") is True   # duy nhất
    assert lich.ds_lich == []

    # Hoàn tác theo thứ tự ngược lại, khôi phục đúng vị trí
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại toàn bộ thao tác huỷ
    assert lich.lam_lai() == "51K-333.33"
    assert lich.lam_lai() == "51K-111.11"
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == []
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại không làm mất _lam_lai
    assert lich.huy_lich("51K-999.99") is False
    try:
        lich.dat_lich("51K-111.11")
        assert False
    except ValueError:
        pass

    # Thao tác thành công mới phải xoá _lam_lai
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
