import pyautogui
import time

class ActionMapper:
    def __init__(self):
        pyautogui.FAILSAFE = False # We handle failsafe manually
        self.screen_w, self.screen_h = pyautogui.size()
        self.last_click_time = 0
        self.click_delay = 0.5 # Seconds between clicks

    def move_mouse(self, x, y):
        # Ensure coordinates are within screen bounds
        x = max(0, min(self.screen_w - 1, x))
        y = max(0, min(self.screen_h - 1, y))
        pyautogui.moveTo(x, y, _pause=False)

    def click(self):
        current_time = time.time()
        if current_time - self.last_click_time > self.click_delay:
            pyautogui.click()
            self.last_click_time = current_time

    def drag_start(self):
        pyautogui.mouseDown()

    def drag_end(self):
        pyautogui.mouseUp()

    def scroll(self, amount):
        pyautogui.scroll(amount)

    def emergency_stop(self):
        # This is a placeholder. The main loop should handle the kill switch logic
        # to break the loop, but this can reset mouse state.
        pyautogui.mouseUp()
