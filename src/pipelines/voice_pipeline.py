import numpy as np 
if not hasattr(np, "row_stack"):
    np.row_stack = np.vstack
from resemblyzer import VoiceEncoder, preprocess_wav
import io
import json
import librosa
import streamlit as st


@st.cache_resource
def load_voice_encoder():
    import torch
    _orig_load = torch.load
    def _compat_load(*args, **kwargs):
        kwargs.setdefault("weights_only", False)
        return _orig_load(*args, **kwargs)
    torch.load = _compat_load
    try:
        return VoiceEncoder()
    finally:
        torch.load = _orig_load


def get_voice_embedding(audio_bytes):
    try:
        if not audio_bytes:
            st.error('Voice recog error: No audio data received.')
            return None
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        wav = preprocess_wav(audio)
        if wav is None or len(wav) == 0:
            st.error('Voice recog error: No speech detected in audio.')
            return None
        embedding = encoder.embed_utterance(wav)
        return embedding.tolist()
    except Exception as e:
        st.error(f'Voice recog error: {e}')
        return None
    

def identify_speaker(new_embedding, candidates_dict, threshold=0.65):
    if new_embedding is None or not candidates_dict:
        return None, 0.0
    
    new_vec = np.asarray(new_embedding, dtype=np.float32)
    best_sid = None
    best_score = -1.0

    for sid, stored_embedding in candidates_dict.items():
        if stored_embedding:
            if isinstance(stored_embedding, str):
                stored_embedding = json.loads(stored_embedding)
            stored_vec = np.asarray(stored_embedding, dtype=np.float32)
            if stored_vec.shape != new_vec.shape:
                continue
            similarity = float(np.dot(new_vec, stored_vec))
            if similarity > best_score:
                best_score = similarity
                best_sid = sid

    if best_score >= threshold:
        return best_sid, best_score
    
    return None, best_score



def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):

    try:
        if not audio_bytes:
            st.error('Bulk process error: No audio data received.')
            return {}
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        if audio.size == 0:
            return {}
        segments = librosa.effects.split(audio, top_db=30)

        identified_results = {}


        for start, end in segments:

            if (end - start) < sr * 0.5:
                continue
            segment_audio = audio[start:end]
            wav = preprocess_wav(segment_audio)
            if wav is None or len(wav) < int(sr * 0.25):
                continue
            embedding = encoder.embed_utterance(wav)


            sid, score = identify_speaker(embedding, candidates_dict, threshold)

            if sid:
                if sid not in identified_results or score > identified_results[sid]:
                    identified_results[sid] = score

        return identified_results
    except Exception as e:
        st.error(f'Bulk process error: {e}')
        return {}