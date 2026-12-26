<<<<<<< HEAD
# Student Grade System

## โครงสร้าง
- index.html เปิดหน้าเว็บ
- web/css/style.css รูปแบบหน้าเว็บ
- web/js/grade-logic.js กฎคำนวณและตรวจคะแนน
- web/js/app.js รับข้อมูลและแสดงผล
- python/grade_logic.py กฎคำนวณ Python
- python/main.py เมนู Terminal
- tests/test_grade.py ชุดทดสอบ Python

## เปิดเว็บ
ดับเบิลคลิก index.html ได้เลย ไฟล์ JavaScript โหลดตามลำดับผ่าน script defer

## รัน Python
เปิด Terminal ที่โฟลเดอร์หลัก แล้วใช้

    python python/main.py

## ทดสอบ
จากโฟลเดอร์หลักใช้

    python -m unittest discover -s tests -v

## เกณฑ์เกรด
80 A, 75 B+, 70 B, 65 C+, 60 C, 55 D+, 50 D, ต่ำกว่า 50 F
ใช้ค่าเฉลี่ยก่อนปัดเศษ และเปรียบเทียบสูงสุด/ต่ำสุดจากค่าเฉลี่ย
ข้อมูลเก็บในหน่วยความจำ เมื่อปิดโปรแกรมหรือรีเฟรชเว็บจะหาย

## เปรียบเทียบภาษา
JavaScript ใช้ function, const/let, Array, Object และ throw Error
Python ใช้ def, list, dict และ raise ValueError
ทั้งสองภาษาตรวจคะแนน 0–100 รวมคะแนน หาค่าเฉลี่ย แล้วตัดเกรด

## Flow หลักของระบบ

เริ่มโปรแกรม
    ↓
รับชื่อนักเรียน
    ↓
รับคะแนน
    ↓
ตรวจสอบชื่อและคะแนน
    ↓
ข้อมูลถูกต้องไหม?
    ├── ไม่ถูก → แสดง Error → รับข้อมูลใหม่
    │
    └── ถูก
         ↓
      คำนวณคะแนนรวม
         ↓
      คำนวณค่าเฉลี่ย
         ↓
      คำนวณเกรด
         ↓
      บันทึกนักเรียนลง List / Array
         ↓
      แสดงผล
         ↓
      หาคะแนนเฉลี่ยสูงสุดและต่ำสุด
=======
# 3_StudentGradeSytem
>>>>>>> 1295c3d300fdb3e09d3e5810292b9944374f4508
