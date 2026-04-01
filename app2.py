import streamlit as st
import pikepdf
import io

# 設定網頁標題
st.set_page_config(page_title="PDF 解鎖神器", page_icon="🔓")

st.title("🔓 PDF 秒速解鎖工具")
st.write("上傳被限制（無法複製、列印）的 PDF 檔案，一鍵輕鬆解鎖！")

# 建立檔案上傳區塊
uploaded_file = st.file_uploader("請選擇你要解鎖的 PDF 檔案", type="pdf")

if uploaded_file is not None:
    # 預留輸入密碼的欄位（如果是打開就需要密碼的那種）
    password = st.text_input("如果檔案有「打開密碼」請填寫（若無則留空）：", type="password")
    
    # 建立一個按鈕來觸發解鎖動作
    if st.button("🚀 開始解鎖"):
        with st.spinner('解鎖中...'):
            try:
                # 讀取 PDF (根據有沒有輸入密碼來決定開啟方式)
                if password:
                    pdf = pikepdf.open(uploaded_file, password=password)
                else:
                    pdf = pikepdf.open(uploaded_file)
                
                # 在記憶體中建立一個虛擬檔案來存解鎖後的 PDF
                output_pdf = io.BytesIO()
                pdf.save(output_pdf)
                output_pdf.seek(0)
                
                st.success("🎉 解鎖成功！")
                
                # 自動產生 _unlock 的新檔名
                original_name = uploaded_file.name
                new_name = original_name.replace(".pdf", "_unlock.pdf")
                
                # 顯示下載按鈕
                st.download_button(
                    label="📥 點擊下載解鎖後的檔案",
                    data=output_pdf,
                    file_name=new_name,
                    mime="application/pdf"
                )
                
            except pikepdf.PasswordError:
                st.error("⚠️ 錯誤：這個檔案有密碼保護，請在上方輸入正確的打開密碼！")
            except Exception as e:
                st.error(f"❌ 發生錯誤：{e}")