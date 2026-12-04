
import pandas as pd
import nltk
import streamlit as st
from nltk.corpus import stopwords

st.set_page_config(page_title="Financial ChatBot", layout="centered")

@st.cache_resource
def load_stopwords():
    try:
        return set(stopwords.words("english"))
    except LookupError:
        nltk.download("stopwords", quiet=True)
        return set(stopwords.words("english"))

@st.cache_data
def load_dataset():
    return pd.read_excel("10-K Fillings Report.xlsx")

try:
    dataset = load_dataset()
    stop_words = load_stopwords()
except Exception as e:
    st.error(f"Unable to load required files or data: {e}")
    st.stop()


def get_response(user_input, dataset):

    keywords = {
        "revenue": "Total Revenue",
        "income": "Net Income",
        "assets": "Total Assets",
        "liabilities": "Total Liabilities",
        "cash flow": "Cash Flow from Operating Activities"
    }

    companies = ["Microsoft", "Apple", "Tesla"]
    years = ["2020", "2021", "2022"]

    tokenize_words = user_input.lower().split()

    filtered_words = [
        word for word in tokenize_words
        if word not in stop_words
    ]

    company_retrieval = [
        company for company in companies
        if company.lower() in filtered_words
    ]

    keyword_retrieval = [
        keyword for keyword in keywords
        if keyword in user_input.lower()
    ]

    year_retrieval = [
        year for year in years
        if year in filtered_words
    ]

    if not (company_retrieval and year_retrieval and keyword_retrieval):
        return "Please include a company name, year, and financial keyword."

    match = dataset[
        (dataset["Company"].str.lower() == company_retrieval[0].lower()) &
        (dataset["year"].astype(str) == year_retrieval[0])
    ]

    if match.empty:
        return "No data found in the dataset."

    col_name = keywords[keyword_retrieval[0]]
    value = match.iloc[0][col_name]

    return (
        f"The {keyword_retrieval[0]} of "
        f"{company_retrieval[0]} in {year_retrieval[0]} is {value}."
    )


st.title("Financial ChatBot")
st.markdown("Ask questions about Microsoft, Apple, or Tesla.")

st.caption("Example: What is the revenue of Apple in 2021?")

user_input = st.text_input("Enter your query")

if st.button("Ask"):
    if user_input.strip():
        response = get_response(user_input, dataset)
        st.markdown("---")
        st.write(response)
    else:
        st.warning("Please enter a question to continue.")
