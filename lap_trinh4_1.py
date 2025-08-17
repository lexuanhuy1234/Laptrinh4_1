import streamlit as st

st.title("Điền thông tin giới thiệu bản thân")

my_progress = st.progress(0)
quiz = ["Bạn tên là gì?", "Bạn bao nhiêu tuổi?", "Bạn thích ăn gì?", "Sở trường của bạn là gì?"]
answer = []
for i in range(len(quiz)):
    ans = st.text_input(quiz[i])
    if len(ans) > 0:
        answer.append(ans)
if st.button("Xác nhận"):
    if len(answer) == len(quiz):
        my_progress.progress(100)
        st.success("Bạn đã hoàn thành các câu hỏi.")
        st.balloons()
        for i in range(len(quiz)):
            st.write(quiz[i], answer[i])
    else:
        my_progress.progress(len(answer) / len(quiz))
        st.warning("Bạn chưa hoàn thành!")
    


