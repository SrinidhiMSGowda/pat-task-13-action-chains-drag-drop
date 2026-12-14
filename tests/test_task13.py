"""Task 13 - ActionChains drag and drop (positive and negative)."""
import pytest

from pages.droppable_page import DroppablePage


@pytest.fixture(name="page")
def fixture_page(driver):
    """Droppable demo, switched into its iframe."""
    return DroppablePage(driver).load()


def test_drag_and_drop_positive(page):
    """Dropping the box on the target changes it to 'Dropped!'."""
    page.drag_to_target()
    assert page.target_text() == "Dropped!"
    assert page.target_highlighted()


def test_target_before_drop_negative(page):
    """Before any drag the target still says 'Drop here'."""
    assert page.target_text() == "Drop here"
    assert not page.target_highlighted()


def test_drop_outside_target_negative(page):
    """Dragging the box away from the target does not drop it."""
    page.drag_by_offset(0, 150)
    assert page.target_text() == "Drop here"
