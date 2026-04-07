import streamlit as st
from PIL import Image
from pyzbar.pyzbar import decode
import pandas as pd

st.set_page_config(page_title="SaveScan אשקלון", page_icon="🛒", layout="centered")

# עיצוב כותרת
st.markdown("<h1 style='text-align: center; color: #1E88E5;'>🛒 SaveScan אשקלון</h1>", unsafe_allow_html=True)
st.write("---")

# אפשרות 1: סריקה מהמצלמה
st.subheader("📸 סרוק ברקוד מהמוצר")
img_file = st.camera_input("לחץ כדי לצלם את הברקוד")

barcode_result = None

if img_file:
    # פענוח הברקוד מהתמונה
    img = Image.open(img_file)
    decoded_objects = decode(img)
    
    if decoded_objects:
        barcode_result = decoded_objects[0].data.decode('utf-8')
        st.success(f"ברקוד זוהה: {barcode_result}")
    else:
        st.warning("לא הצלחתי לזהות ברקוד בתמונה. נסה לקרב את המצלמה או לשפר תאורה.")

# אפשרות 2: הקלדה ידנית (לגיבוי)
if not barcode_result:
    barcode_result = st.text_input("או הכנס ברקוד ידנית:")

# --- מנוע השוואת המחירים ---
if barcode_result:
    # כאן בעתיד נחבר את ה-Database האמיתי שלנו
    # בינתיים נשתמש בנתונים לדוגמה
    mock_data = {
        "7290000066263": {"name": "קוטג' תנובה 5%", "prices": {"יוחננוף": 5.80, "רמי לוי": 5.90, "שופרסל": 6.40}},
        "7290004131074": {"name": "במבה אסם 80 גרם", "prices": {"יוחננוף": 4.00, "רמי לוי": 4.20, "שופרסל": 4.90}}
    }
    
    product = mock_data.get(barcode_result)
    
    if product:
        st.info(f"מוצר: **{product['name']}**")
        
        # תצוגת טבלה מעוצבת
        df = pd.DataFrame(product['prices'].items(), columns=['סניף', 'מחיר'])
        df = df.sort_values(by='מחיר')
        
        st.table(df)
        
        cheapest_store = df.iloc[0]['סניף']
        cheapest_price = df.iloc[0]['מחיר']
        st.balloons() # חגיגת חיסכון!
        st.success(f"הכי משתלם לקנות ב**{cheapest_store}** ב-{cheapest_price} ₪")
    else:
        st.error("המוצר עדיין לא במאגר שלנו. אנחנו עובדים על זה!")

st.write("---")
st.caption("SaveScan v1.0 | פותח עבור תושבי אשקלון")