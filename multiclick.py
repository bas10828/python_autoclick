import pyautogui
import keyboard
import time

# กำหนดตำแหน่ง 2 จุด
positions = [(532, 592), (1860, 943)]  # เปลี่ยนตำแหน่งที่สองตามต้องการ
clicks = 0
max_clicks = 50000

print("จะเริ่มคลิกใน 3 วินาที... กด Esc เพื่อหยุด")
time.sleep(3)

current = 0  # ใช้สำหรับสลับตำแหน่ง

while clicks < max_clicks:
    if keyboard.is_pressed('esc'):
        print("หยุดการคลิกโดยผู้ใช้")
        break
    x, y = positions[current]
    pyautogui.click(x, y)
    clicks += 1
    current = 1 - current  # สลับระหว่าง 0 และ 1
    time.sleep(0.001)  # ปรับความเร็วได้

print(f"คลิกไปทั้งหมด {clicks} ครั้ง")
