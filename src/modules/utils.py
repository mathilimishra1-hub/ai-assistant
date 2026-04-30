import datetime
import webbrowser
import os
import pyautogui


def get_current_time():
    return datetime.datetime.now().strftime("%I:%M %p")


def get_current_date():
    return datetime.datetime.now().strftime("%d %B %Y")


def open_website(url):
    webbrowser.open(url)


def take_screenshot(filename=None):
    if filename is None:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"

    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    return os.path.abspath(filename)
