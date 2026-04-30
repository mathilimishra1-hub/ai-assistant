import os
import webbrowser


def open_application(app):
    os.system(f"start {app}")


def open_website(url):
    webbrowser.open(url)
