import streamlit as st
import random

st.title("✊ Oẳn Tù Tì")

lua_chon = st.selectbox(
    "Chọn",
    ["Kéo", "Búa", "Bao"]
)

if st.button("Chơi"):

    may = random.choice(
        ["Kéo", "Búa", "Bao"]
    )

    st.write(f"🤖 Máy chọn: {may}")

    if lua_chon == may:
        st.info("Hòa")
        print("Hòa")
        print(f"Bạn có muốn chơi lại không?")

        if st.number_input("Nhập 1 để chơi lại, 0 để thoát", min_value=0, max_value=1) == 1:
            st.experimental_rerun()

        else: 
            st.write("Cảm ơn bạn đã chơi!")
            st.stop()


    elif (
        (lua_chon == "Kéo" and may == "Bao")
        or
        (lua_chon == "Búa" and may == "Kéo")
        or
        (lua_chon == "Bao" and may == "Búa")
    ):
        st.success("Bạn thắng!")
        print("Bạn thắng!")
        if st.number_input("Nhập 1 để chơi lại, 0 để thoát", min_value=0, max_value=1) == 1:
            st.experimental_rerun()
        
        else: 
            st.write("Cảm ơn bạn đã chơi!")
            st.stop()

    else:
        st.error("Bạn thua!")
        print("Bạn thua!")
        if st.number_input("Nhập 1 để chơi lại, 0 để thoát", min_value=0, max_value=1) == 1:
            st.experimental_rerun()
        
        else: 
            st.write("Cảm ơn bạn đã chơi!")
            st.stop()

