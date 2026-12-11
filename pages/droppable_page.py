"""jqueryui droppable demo (inside an iframe)."""
from selenium.webdriver.common.by import By  # noqa: F401
from pages.base_page import BasePage


class DroppablePage(BasePage):
    """jqueryui droppable demo (inside an iframe)."""

    DEMO_IFRAME = None  # TODO: (By.XPATH, '...')
    DRAGGABLE = None  # TODO: (By.XPATH, '...')
    DROPPABLE = None  # TODO: (By.XPATH, '...')

    def drag_to_target(self):
        """Switch into the iframe and drag the box onto the target."""
        raise NotImplementedError

    def target_text(self):
        """Return the drop target's text."""
        raise NotImplementedError
