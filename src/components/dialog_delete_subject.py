import streamlit as st
from src.database.db import delete_subject


@st.dialog("Delete Subject")
def delete_subject_dialog(subject_id, subject_name, subject_code, teacher_id):
    st.warning(
        f"Are you sure you want to delete **{subject_name} ({subject_code})**? "
        "This will also remove all enrolled students and attendance records for this subject."
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cancel", type="secondary", width="stretch", key=f"cancel_del_{subject_id}"):
            st.rerun()

    with col2:
        if st.button("Delete Subject", type="tertiary", icon=":material/delete:", width="stretch", key=f"confirm_del_{subject_id}"):
            try:
                delete_subject(subject_id, teacher_id)
                st.toast(f"Deleted {subject_name} ({subject_code})")
                st.rerun()
            except Exception as e:
                st.error(f"Could not delete subject: {e}")
