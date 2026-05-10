# import streamlit as st
# import pandas as pd
# import tempfile
# import os

# from utils.scraper import scrape_news
# from utils.chunker import split_txt_by_articles

# st.set_page_config(
#     page_title="News Scraper",
#     layout="wide"
# )

# st.title("📰 AI News Scraper")

# uploaded_file = st.file_uploader(
#     "Upload Excel File",
#     type=["xlsx"]
# )

# leader_name = st.text_input(
#     "Leader Name",
#     value="Devendra Fadnavis"
# )

# chunk_size = st.number_input(
#     "Chunk Size KB",
#     value=3000
# )

# if st.button("Start Scraping"):

#     if uploaded_file:

#         temp_dir = tempfile.mkdtemp()

#         input_path = os.path.join(temp_dir, uploaded_file.name)

#         with open(input_path, "wb") as f:
#             f.write(uploaded_file.read())

#         st.info("Scraping started...")

#         txt_output, failed_output = scrape_news(
#             input_path,
#             leader_name
#         )

#         st.success("Scraping completed")

#         st.download_button(
#             "Download TXT",
#             data=open(txt_output, "rb"),
#             file_name=os.path.basename(txt_output)
#         )

#         if os.path.exists(failed_output):
#             st.download_button(
#                 "Download Failed Links",
#                 data=open(failed_output, "rb"),
#                 file_name=os.path.basename(failed_output)
#             )

#         chunks = split_txt_by_articles(
#             txt_output,
#             chunk_size_kb=chunk_size,
#             output_dir=temp_dir
#         )

#         st.success(f"{len(chunks)} chunks created")
import streamlit as st
import tempfile
import os

from utils.scraper import scrape_news

st.set_page_config(
    page_title="AI News Scraper",
    layout="wide"
)

st.title("📰 Multi-Language News Scraper")

st.write("""
Upload an Excel file containing a column named:
- Links
""")

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx"]
)

if st.button("Start Scraping"):

    if uploaded_file is not None:

        temp_dir = tempfile.mkdtemp()

        input_path = os.path.join(
            temp_dir,
            uploaded_file.name
        )

        with open(input_path, "wb") as f:
            f.write(uploaded_file.read())

        st.info("Scraping started...")

        txt_output = scrape_news(input_path)

        st.success("Scraping completed")

        with open(txt_output, "rb") as f:

            st.download_button(
                "Download TXT File",
                data=f,
                file_name="scraped_news.txt",
                mime="text/plain"
            )

    else:
        st.warning("Please upload Excel file")