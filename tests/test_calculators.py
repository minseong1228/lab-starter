import pytest

from harbor_portal.calculators import calc_restore_storage_gb, calc_termination_penalty


def test_restore_storage_dev_07() -> None:
    # DEV-07: 43GB -> 2 * 43 = 86 -> 10GB 올림 = 90GB
    assert calc_restore_storage_gb(43) == 90


def test_restore_storage_exact_multiple() -> None:
    assert calc_restore_storage_gb(50) == 100
    assert calc_restore_storage_gb(0) == 0


def test_restore_storage_negative_raises() -> None:
    with pytest.raises(ValueError):
        calc_restore_storage_gb(-1)


def test_termination_penalty_dev_08() -> None:
    # DEV-08: 누적 할인 60만 + 잔여 기본요금 200만 * 20% = 100만 (항목명: 변경 요금)
    res = calc_termination_penalty(600_000, 2_000_000)
    assert res["penalty_krw"] == 1_000_000
    assert res["billing_item"] == "변경 요금"
    assert res["citation"] == "HS-POL-002 Rev.1.8 제2조"


def test_termination_penalty_zero_inputs_return_zero() -> None:
    res = calc_termination_penalty(0, 0)

    assert res["penalty_krw"] == 0
    assert res["billing_item"] == "변경 요금"


def test_termination_penalty_rejects_unconfirmed_fractional_won() -> None:
    with pytest.raises(ValueError, match="Rounding policy"):
        calc_termination_penalty(0, 3)


def test_termination_penalty_accepts_exact_whole_won_component() -> None:
    res = calc_termination_penalty(0, 5)

    assert res["penalty_krw"] == 1


@pytest.mark.parametrize(
    ("total_discount_krw", "remaining_base_fee_krw"),
    [(-1, 0), (0, -1), (-1, -1)],
)
def test_termination_penalty_negative_amounts_raise(
    total_discount_krw: int, remaining_base_fee_krw: int
) -> None:
    with pytest.raises(ValueError):
        calc_termination_penalty(total_discount_krw, remaining_base_fee_krw)


def test_termination_penalty_basis_difference_remains_unresolved() -> None:
    list_price_basis = calc_termination_penalty(900_000, 6_000_000)
    discounted_price_basis = calc_termination_penalty(900_000, 5_100_000)

    assert list_price_basis["penalty_krw"] == 2_100_000
    assert discounted_price_basis["penalty_krw"] == 1_920_000
    assert list_price_basis["penalty_krw"] - discounted_price_basis["penalty_krw"] == 180_000
