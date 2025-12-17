import pyautogui
import keyboard
import time

presses = 0
max_presses = 50000  # จำนวนกดสูงสุด

print("จะเริ่มกดปุ่ม 'L' ใน 3 วินาที... กด Esc เพื่อหยุด")
time.sleep(3)

while presses < max_presses:
    if keyboard.is_pressed('esc'):
        print("หยุดการกดโดยผู้ใช้")
        break
    pyautogui.press('l')  # กดปุ่ม L
    presses += 1
    time.sleep(0.01)  # หน่วงเวลาเล็กน้อยระหว่างการกด

print(f"กดปุ่ม 'L' ไปทั้งหมด {presses} ครั้ง")
