"""Task 13 - drag the white box into the yellow box on jqueryui.com.

Run:  python main.py
"""
from selenium import webdriver

from pages.droppable_page import DroppablePage


def main():
    """Perform the drag and drop and print the result."""
    driver = webdriver.Chrome()
    try:
        page = DroppablePage(driver).load()
        print("Before:", page.target_text())
        page.drag_to_target()
        print("After :", page.target_text())
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
