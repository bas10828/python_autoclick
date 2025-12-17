import pyautogui
import keyboard
import time

x, y = 1879, 1007  # ตำแหน่งคลิก
clicks = 0
max_clicks = 50000  # จำนวนคลิกสูงสุด (หรือลูปตลอดไปถ้าต้องการ)

print("จะเริ่มคลิกใน 3 วินาที... กด Esc เพื่อหยุด")
time.sleep(3)

while clicks < max_clicks:
    if keyboard.is_pressed('esc'):
        print("หยุดการคลิกโดยผู้ใช้")
        break
    pyautogui.click(x, y)
    clicks += 1
    time.sleep(0.01)  # ปรับให้เร็วหรือน้อยได้

print(f"คลิกไปทั้งหมด {clicks} ครั้ง")
