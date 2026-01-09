import streamlit as st
import pandas as pd
from datetime import datetime

st.title("📝 我的 Python 執行記錄器")

# 這裡就是你要的「網頁式互動」
note = st.text_input("輸入你想紀錄的內容：", placeholder="例如：測試第一次部署")

if st.button("執行並紀錄"):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    st.success(f"執行成功！時間：{now}")
    
    # 顯示結果紀錄表
    df = pd.DataFrame({"執行時間": [now], "內容": [note]})
    st.write("---")
    st.subheader("目前紀錄")
    st.table(df)
