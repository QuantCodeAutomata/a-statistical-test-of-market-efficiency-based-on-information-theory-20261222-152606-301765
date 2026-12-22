import numpy as np
import pytest

from src.error_bound import asymptotic_error_bound, expected_slope, lah_number, loglog_slope


def test_lah_numbers_order_4():
    assert [lah_number(4, l) for l in range(1, 5)] == [24, 36, 12, 1]


def test_bound_value_q2_n200_order_of_magnitude():
    assert asymptotic_error_bound(200, 2) == pytest.approx(0.0137, abs=5e-4)


def test_lower_q_gives_lower_bound_for_all_n():
    n = np.arange(1, 1001)
    b = [asymptotic_error_bound(n, q) for q in (2, 3, 4, 5)]
    assert all(np.all(b[i] < b[i + 1]) for i in range(3))


@pytest.mark.parametrize("q", [2, 3, 4, 5])
def test_loglog_slope_matches_rate(q):
    n = np.arange(200, 1001)
    assert loglog_slope(n, asymptotic_error_bound(n, q)) == pytest.approx(expected_slope(q))
    assert expected_slope(2) == -1.75


def test_bound_is_linear_in_epsilon_and_positive():
    assert asymptotic_error_bound(300, 3, epsilon=2.0) == pytest.approx(2 * asymptotic_error_bound(300, 3))
    assert asymptotic_error_bound(300, 3) > 0


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        asymptotic_error_bound(100, 1)
    with pytest.raises(ValueError):
        asymptotic_error_bound(0, 2)
