"""Regression tests for safe expression evaluation."""

import pytest

from framework.graph.safe_eval import safe_eval


def test_boolop_and_short_circuits_on_falsy_left_operand():
    """False and <error> should return False without evaluating right side."""
    assert safe_eval("False and missing_name") is False


def test_boolop_or_short_circuits_on_truthy_left_operand():
    """True or <error> should return True without evaluating right side."""
    assert safe_eval("True or missing_name") is True


def test_boolop_and_still_evaluates_right_when_needed():
    """True and <error> must still evaluate right side and raise."""
    with pytest.raises(NameError, match="missing_name"):
        safe_eval("True and missing_name")


def test_boolop_or_still_evaluates_right_when_needed():
    """False or <error> must still evaluate right side and raise."""
    with pytest.raises(NameError, match="missing_name"):
        safe_eval("False or missing_name")
