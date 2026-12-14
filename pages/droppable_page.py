"""jQuery UI droppable demo (the demo lives inside an iframe)."""
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class DroppablePage(BasePage):
    """Page object for https://jqueryui.com/droppable/."""

    URL = "https://jqueryui.com/droppable/"
    DEMO_IFRAME = (By.CSS_SELECTOR, "iframe.demo-frame")
    DRAGGABLE = (By.ID, "draggable")
    DROPPABLE = (By.ID, "droppable")

    def load(self):
        """Open the page and switch into the demo iframe."""
        self.open(self.URL)
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(self.DEMO_IFRAME))
        self.find(self.DRAGGABLE)
        return self

    def drag_to_target(self):
        """Drag the white box onto the yellow box with ActionChains."""
        source = self.find(self.DRAGGABLE)
        target = self.find(self.DROPPABLE)
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def drag_by_offset(self, x_offset, y_offset):
        """Drag the white box by an offset (used to miss the target)."""
        source = self.find(self.DRAGGABLE)
        ActionChains(self.driver).drag_and_drop_by_offset(
            source, x_offset, y_offset).perform()

    def target_text(self):
        """Text shown in the drop target."""
        return self.find(self.DROPPABLE).text

    def target_highlighted(self):
        """True when the target has the 'dropped' highlight class."""
        return "ui-state-highlight" in self.find(self.DROPPABLE).get_attribute("class")
