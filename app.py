import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import ChatPromptTemplate

# tạo giao diện web
st.title("AI Agent - Chuyên Gia Khoa Học Máy Tính")
cau_hoi = st.text_input("Nhập yêu cầu của bạn:") #nhập yêu cầu vào input

if cau_hoi:
    #tạo công cụ tìm kiếm cho Agent
    tim_kiem = DuckDuckGoSearchRun()
    cac_cong_cu = [
        Tool(
            name="TimKiemInternet",
            func=tim_kiem.run,
            description="Tìm kiếm tài liệu lập trình, thuật toán, và kiến thức Khoa học máy tính."
        )#dòng này chú thích cho AI tìm kiếm dữ liệu nếu chưa biết
    ]

    # tạo nguồn tìm kiếm
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key="NHẬP-API-KEY")

    # tạo promt
    kich_ban = ChatPromptTemplate.from_messages([
        ("system", "Bạn là một chuyên gia Khoa học máy tính. Hãy dùng công cụ tìm kiếm khi cần."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    agent = create_tool_calling_agent(llm, cac_cong_cu, kich_ban)
    nguoi_quan_ly = AgentExecutor(agent=agent, tools=cac_cong_cu, verbose=True)

    #thực hành
    ket_qua = nguoi_quan_ly.invoke({"input": cau_hoi})
    
    # --- BỘ LỌC LÀM SẠCH CÂU TRẢ LỜI ---
    du_lieu_tho = ket_qua["output"]
    cau_tra_loi_sach = ""
    
    # Nếu dữ liệu trả về bị gói trong danh sách (list)
    if isinstance(du_lieu_tho, list):
        for phan in du_lieu_tho:
            if isinstance(phan, dict):
                cau_tra_loi_sach += phan.get('text', '')
            elif isinstance(phan, str):
                cau_tra_loi_sach += phan
    else:
        # Nếu đã là chữ bình thường thì giữ nguyên
        cau_tra_loi_sach = str(du_lieu_tho)
        
    st.success(cau_tra_loi_sach)