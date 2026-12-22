import streamlit as st
from PIL import Image
import numpy as np

from src.database.db import update_student_face, update_student_voice, delete_student
from src.pipelines.face_pipeline import get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding


@st.dialog("Manage Face & Voice")
def manage_profile_dialog(student_data):
    student_id = student_data["student_id"]

    st.subheader("Update Face Data")
    st.caption("Take a clear photo of your face to replace your saved FaceID.")
    new_face_photo = st.camera_input("Capture new face photo", key=f"update_face_{student_id}")
    if st.button("Save New Face", type="primary", width="stretch", disabled=new_face_photo is None, key=f"save_face_{student_id}"):
        with st.spinner("Updating face data..."):
            img = np.array(Image.open(new_face_photo).convert("RGB"))
            encodings = get_face_embeddings(img)
            if len(encodings) == 0:
                st.warning("No face detected. Please try again.")
            elif len(encodings) > 1:
                st.warning("Multiple faces detected. Make sure only your face is visible.")
            else:
                res = update_student_face(student_id, encodings[0].tolist())
                if res:
                    train_classifier()
                    st.session_state.student_data = res[0]
                    st.toast("Face data updated successfully!")
                    st.rerun()
                else:
                    st.error("Failed to update face data.")

    st.divider()

    st.subheader("Manage Voice Data")
    has_voice = bool(student_data.get("voice_embedding"))
    if has_voice:
        st.caption("Voice profile status: Registered")
    else:
        st.caption("Voice profile status: Not registered")

    new_voice_audio = st.audio_input("Record a short phrase (e.g., I am present)", key=f"update_voice_{student_id}")

    vc1, vc2 = st.columns(2)
    with vc1:
        if st.button("Save New Voice", type="primary", width="stretch", disabled=new_voice_audio is None, key=f"save_voice_{student_id}"):
            with st.spinner("Updating voice data..."):
                voice_emb = get_voice_embedding(new_voice_audio.read())
                if voice_emb is not None:
                    res = update_student_voice(student_id, voice_emb)
                    if res:
                        st.session_state.student_data = res[0]
                        st.toast("Voice data updated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to update voice data.")
    with vc2:
        if st.button("Remove Voice", type="secondary", width="stretch", disabled=not has_voice, key=f"remove_voice_{student_id}"):
            res = update_student_voice(student_id, None)
            if res:
                st.session_state.student_data = res[0]
                st.toast("Voice data removed.")
                st.rerun()
            else:
                st.error("Failed to remove voice data.")

    st.divider()

    st.subheader("Delete Profile")
    confirm_delete = st.checkbox(
        "I understand this will delete my face, voice, enrollments, and attendance records.",
        key=f"confirm_del_student_{student_id}",
    )
    if st.button("Delete My Profile", type="tertiary", icon=":material/delete:", width="stretch", disabled=not confirm_delete, key=f"del_student_{student_id}"):
        try:
            delete_student(student_id)
            train_classifier()
            st.session_state["is_logged_in"] = False
            st.session_state.pop("student_data", None)
            st.toast("Profile deleted. You can register again anytime.")
            st.rerun()
        except Exception as e:
            st.error(f"Could not delete profile: {e}")
