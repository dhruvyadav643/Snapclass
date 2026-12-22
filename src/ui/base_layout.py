import streamlit as st
def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }

                .stApp div[data-testid="stColumn"] h2,
                .stApp div[data-testid="stColumn"] h2 *,
                .stApp div[data-testid="stColumn"] h3,
                .stApp div[data-testid="stColumn"] h4,
                .stApp div[data-testid="stColumn"] p,
                .stApp div[data-testid="stColumn"] label,
                .stApp div[data-testid="stColumn"] [data-testid="stCaptionContainer"] {
                    color: #000000 !important;
                }

                .stApp div[data-testid="stColumn"] button,
                .stApp div[data-testid="stColumn"] button *,
                .stApp div[data-testid="stColumn"] button [data-testid="stMarkdownContainer"],
                .stApp div[data-testid="stColumn"] button [data-testid="stMarkdownContainer"] * {
                    color: #FFFFFF !important;
                }
        </style>  

                """
            ,unsafe_allow_html=True)
def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

                [data-testid="stMain"] h1, [data-testid="stMain"] h1 *,
                [data-testid="stMain"] h2, [data-testid="stMain"] h2 *,
                [data-testid="stMain"] h3, [data-testid="stMain"] h3 *,
                [data-testid="stMain"] h4, [data-testid="stMain"] h4 *,
                [data-testid="stMain"] label, [data-testid="stMain"] label *,
                [data-testid="stMain"] [data-testid="stWidgetLabel"],
                [data-testid="stMain"] [data-testid="stWidgetLabel"] *,
                [data-testid="stMain"] [data-testid="stMarkdownContainer"],
                [data-testid="stMain"] [data-testid="stMarkdownContainer"] *,
                [data-testid="stMain"] [data-testid="stCaptionContainer"],
                [data-testid="stMain"] [data-testid="stCaptionContainer"] * {
                    color: #000000 !important;
                }

                [data-testid="stMain"] [data-testid="stAlertContainer"],
                [data-testid="stMain"] [data-testid="stAlertContainer"] *,
                [data-testid="stMain"] [data-testid="stAlertContainer"] [data-testid="stMarkdownContainer"],
                [data-testid="stMain"] [data-testid="stAlertContainer"] [data-testid="stMarkdownContainer"] *,
                [data-testid="stMain"] [data-testid="stAlertContainer"] p,
                [data-testid="stMain"] [data-testid="stAlertContainer"] span {
                    color: #FFFFFF !important;
                }

                [data-testid="stMain"] button,
                [data-testid="stMain"] button *,
                [data-testid="stMain"] button [data-testid="stMarkdownContainer"],
                [data-testid="stMain"] button [data-testid="stMarkdownContainer"] *,
                [data-testid="stMain"] button p,
                [data-testid="stMain"] button span {
                    color: #FFFFFF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
def style_base_layout():
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
        </style>  

                """
            ,unsafe_allow_html=True)  