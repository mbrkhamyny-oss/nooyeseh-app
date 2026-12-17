import streamlit as st
from google import genai
from docx import Document
import io

st.set_page_config(page_title="نویسه | دستیار قرارداد", page_icon="📝", layout="centered")

# 🎨 استایل فارسی و خوشگل
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;700&display=swap');
    html, body, [class*="css"] {
        font-family: 'Vazirmatn', Tahoma, sans-serif;
        direction: rtl;
        text-align: right;
    }
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
    }
    .hero {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 18px;
        padding: 24px;
        text-align: center;
        margin-bottom: 20px;
    }
    .hero h1 { color: #38bdf8; margin-bottom: 8px; }
    .hero p { color: #cbd5e1; font-size: 15px; }
    .stButton>button {
        background: linear-gradient(90deg, #0ea5e9, #6366f1);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 10px 24px;
        font-weight: bold;
        width: 100%;
    }
    .stTextArea textarea {
        direction: rtl;
        text-align: right;
        font-family: 'Vazirmatn', Tahoma, sans-serif;
    }
</style>
""", unsafe_allow_html=True)

# 🔑 کلید API
API_KEY = "اینجا-کلید-خودت-رو-بذار"
client = genai.Client(api_key=API_KEY)

# 🏷️ هدر
st.markdown("""
<div class="hero">
    <h1>📝 نویسه</h1>
    <p>دستیار هوشمند پیش‌نویس قرارداد و اسناد کسب‌وکار</p>
</div>
""", unsafe_allow_html=True)

st.subheader("اطلاعات قرارداد را وارد کنید:")

with st.form("contract_form"):
    contract_type = st.selectbox(
        "نوع قرارداد",
        ["قرارداد فریلنسری", "قرارداد فروشگاه اینترنتی"]
    )
    party_a = st.text_input("نام طرف اول (مثلاً: آقای احمدی)")
    party_b = st.text_input("نام طرف دوم (مثلاً: خانم رضایی)")
    subject = st.text_input("موضوع قرارداد (مثلاً: طراحی وب‌سایت)")
    amount = st.number_input("مبلغ قرارداد (به تومان)", min_value=0, step=100000)
    submitted = st.form_submit_button("✨ ساخت پیش‌نویس با هوش مصنوعی")

if submitted:
    if not party_a or not party_b or not subject:
        st.warning("لطفاً حداقل نام طرفین و موضوع قرارداد را وارد کنید.")
    else:
        with st.spinner("هوش مصنوعی در حال نوشتن قرارداد است... ⏳"):
            try:
                if contract_type == "قرارداد فروشگاه اینترنتی":
                    prompt = f"""
                    تو یک دستیار حقوقی هستی. بر اساس اطلاعات زیر یک پیش‌نویس قرارداد رسمی برای ساخت فروشگاه اینترنتی به زبان فارسی بنویس.
                    اطلاعات:
                    - طرف اول (کارفرما): {party_a}
                    - طرف دوم (مجری): {party_b}
                    - موضوع: {subject}
                    - مبلغ: {amount} تومان
                    
                    حتماً این بخش‌ها را دقیقاً در قرارداد بیاور:
                    1. مشخصات کامل طرفین (کد ملی، آدرس، شماره تماس)
                    2. موضوع (ساخت فروشگاه اینترنتی + قرارداد نگهداری ماهانه)
                    3. پرداخت (پیش‌پرداخت، تحویل، راه‌اندازی)
                    4. زمان‌بندی (فازبندی با تاریخ تحویل هر فاز)
                    5. توافق سطح خدمات (زمان پاسخ، زمان رفع خرابی، گزارش ماهانه عملکرد)
                    6. مالکیت (کد، دامنه و محتوا به نام کارفرما)
                    7. شرایط فسخ، جریمه تأخیر، تحویل مدارک
                    
                    متن را به صورت ساده و بدون علامت‌های اضافی بنویس.
                    حتماً در انتهای متن بنویس: "این متن صرفاً یک پیش‌نویس است و جایگزین مشاوره حقوقی نیست."
                    """
                else:
                    prompt = f"""
                    تو یک دستیار حقوقی هستی. بر اساس اطلاعات زیر یک پیش‌نویس قرارداد رسمی فریلنسری به زبان فارسی بنویس.
                    اطلاعات:
                    - طرف اول: {party_a}
                    - طرف دوم: {party_b}
                    - موضوع قرارداد: {subject}
                    - مبلغ: {amount} تومان
                    
                    در ابتدای قرارداد، حتماً بخشی برای مشخصات کامل طرفین (نام، کد ملی، آدرس، شماره تماس) با جای خالی در نظر بگیر.
                    متن را به صورت ساده بنویس.
                    حتماً در انتهای متن بنویس: "این متن صرفاً یک پیش‌نویس است و جایگزین مشاوره حقوقی نیست."
                    """
                
                response = client.models.generate_content(
                    model='gemini-3.8-flash',
                    contents=prompt,
                )
                
                st.success("✅ پیش‌نویس آماده شد!")
                st.text_area("متن قرارداد:", value=response.text, height=400)
                
                doc = Document()
                doc.add_paragraph(response.text)
                bio = io.BytesIO()
                doc.save(bio)
                
                st.download_button(
                    label="📥 دانلود فایل Word",
                    data=bio.getvalue(),
                    file_name="قرارداد.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
                
            except Exception as e:
                st.error(f"خطایی رخ داد: {e}")
