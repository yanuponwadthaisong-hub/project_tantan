from microbit import *
import tm1637 # ต้องมั่นใจว่ามีการเพิ่มไฟล์ library tm1637 ในโปรเจกต์

# 1. ตั้งค่าพิน (CLK = P1, DIO = P2)
display = tm1637.connect(pin1, pin2)

# 2. ตั้งค่าเวลาเริ่มต้น
time_count = 10

while True:
    # เมื่อกดปุ่ม A ให้เริ่มนับถอยหลัง
    if button_a.is_pressed():
        while time_count >= 0:
            display.show(time_count) # แสดงตัวเลขบนจอ 4 หลัก
            sleep(1000)              # รอ 1 วินาที
            time_count -= 1          # ลดค่าลงทีละ 1
        
        # เมื่อนับจบอาจจะสั่งให้แสดงผลบางอย่าง
        display.show("0000")