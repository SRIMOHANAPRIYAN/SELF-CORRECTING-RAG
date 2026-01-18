import streamlit as st
from src.graph import app

st.set_page_config(page_title="Advanced RAG Agent", page_icon="🕵️")

st.title("🕵️ Advanced Hybrid Agent")
st.caption("I check your PDF first. If the answer isn't there, I search the Google/Web automatically.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        with st.status("🕵️ Agent is thinking...", expanded=True) as status:
            inputs = {"question": prompt}
            
            # Streaming the graph steps
            for output in app.stream(inputs):
                for key, value in output.items():
                    if key == "retrieve":
                        st.write("Checking PDF Documents...")
                    elif key == "grade_documents":
                        if "documents" in value and len(value["documents"]) > 0:
                            st.write("Relevant information found in PDF.")
                        else:
                            st.write("PDF info not relevant.")
                    elif key == "web_search":
                        st.write("PDF Failed. Searching the Internet...")
                    elif key == "generate":
                        st.write("Synthesizing answer...")
                        full_response = value["generation"]

            status.update(label="Answer Ready!", state="complete", expanded=False)

        message_placeholder.markdown(full_response)
        st.session_state.messages.append({"role": "assistant", "content": full_response})