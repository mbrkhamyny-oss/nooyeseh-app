import streamlit as st
from google import genai
from docx import Document
import io

# ⚠️ اینجا کلید API خودت رو بذار (بین دو تا دابل کوتیشن)
API_KEY = "YOUR_API_KEY_HERE" 

# تنظیم کلاینت گوگل
client = genai.Client(api_key=API_KEY)

# تنظیم ظاهر صفحه
st.title("نویسه")
st.write("دستیار پیش‌نویس قرارداد و اسناد کسب‌وکار")
st.divider()

# ساخت فرم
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
    
    submitted = st.form_submit_button("ساخت پیش‌نویس با هوش مصنوعی")

# وقتی دکمه زده شد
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
                    
                    متن را به صورت ساده و بدون هیچ علامت نگارشی خاص بنویس.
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
                    متن را به صورت ساده و بدون هیچ علامت نگارشی خاص بنویس.
                    حتماً در انتهای متن بنویس: "این متن صرفاً یک پیش‌نویس است و جایگزین مشاوره حقوقی نیست."
                    """
                
                response = client.models.generate_content(
                    model='gemini-3.8-flash',
                    contents=prompt,
                )
                
                st.success("پیش‌نویس آماده شد!")
                st.text_area("متن قرارداد:", value=response.text, height=400)
                
                doc = Document()
                doc.add_paragraph(response.text)
                bio = io.BytesIO()
                doc.save(bio)
                
                st.download_button(
                    label="دانلود فایل Word",
                    data=bio.getvalue(),
                    file_name="قرارداد.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
                
            except Exception as e:
                st.error(f"خطایی رخ داد: {e}")
