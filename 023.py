import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="WARANGKANA & NOODLE",
    page_icon="🍜"
)

#กำหนดราคาตั๋ว
prices = {
    "ก๋วยเตี๋ยวน้ำใส": 50,
    "ก๋วยเตี๋ยวต้มยำ": 60,
    "ก๋วยเตี๋ยวเย็นตาโฟ": 60
}

#แสดงหัวข้อเว็บไซต์
st.title("🍜 WARANGKANA & NOODLE")
st.write("ระบบจองคิวและคิดเงินร้านก๋วยเตี๋ยว")

st.divider()

#แสดงเมนูอาหาร
st.subheader("เมนูอาหาร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ก๋วยเตี๋ยวน้ำใส")
  st.write("50 บาท")

with col2:
  st.info("ก๋วยเตี๋ยวต้มยำ")
  st.write("60 บาท")

with col3:
  st.info("Premium")
  st.write("400 บาท")

st.divider()

#แบบฟอร์มสั่งอาหาร
st.subheader("แบบฟอร์มสั่งอาหาร")

name = st.text_input("ชื่อลูกค้า")

service = st.selectbox(
    "เลือกรูปแบบการรับอาหาร",
    ["ทานที่ร้าน", "สั่งกลับบ้าน"]
)

menu = st.selectbox(
    "เลือกเมนูอาหาร",
    ["ก๋วยเตี๋ยวน้ำใส", "ก๋วยเตี๋ยวต้มยำ", "ก๋วยเตี๋ยวเย็นตาโฟ"]
)

quantity = st.number_input(
    "จำนวนชาม",
    min_value=1,
    max_value=20,
    value=1
)

extra = st.checkbox("เพิ่มลูกชิ้น (+10 บาท)")


#คำนวณราคาอาหาร
price = prices[menu]
extra_price = 10 if extra else 0
total = price * quantity

st.write("ราคาต่อชาม: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งอาหาร"):
  if name == " ":
    st.error("กรุณากรอกชื่อลูกค้า")
  else:
    st.success("จองคิวเรียบร้อยแล้ว!")

    st.subheader("สรุปรายการสั่งอาหาร")

    st.write("ชื่อลูกค้า:",name)
    st.write("รูปแบบการรับอาหาร:",service)
    st.write("เมนูอาหาร:", menu)
    st.write("จำนวน:",quantity,"ชาม")
    st.write("เพิ่มลูกชิ้น:", "ใช่" if extra else "ไม่")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("WARANGKANA & NOODLE")
