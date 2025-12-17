import pyautogui
import time

x, y = 1875, 928

time.sleep(3)  # รอ 3 วินาที ก่อนเริ่มคลิก

start = time.time()
for i in range(5000):
    pyautogui.click(x, y, interval=0)
end = time.time()

print(f"100 clicks ใช้เวลา {end - start:.4f} วินาที")
