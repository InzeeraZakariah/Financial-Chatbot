import pandas as pd
import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
import streamlit as st


dataset = pd.read_excel("10-K Fillings Report.xlsx")


def get_response(user_input,dataset):


    keywords = {
        'revenue': 'Total Revenue',
        'income': 'Net Income',
        'assets': 'Total Assets',
        'liabilities': 'Total Liabilities',
        'cash flow': 'Cash Flow from Operating Activities'
    }
    companies = ['Microsoft','Apple','Tesla']
    years = ['2020','2021','2022']
    
    
    tokenize_words = user_input.split()
    stopwords_removal = [word for word in tokenize_words if word not in stopwords.words('english')]

    company_retrieval = [company for company in stopwords_removal if company.lower() in [c.lower() for c in companies]]
    keyword_retrieval = [keyword for keyword in keywords if keyword in user_input] 
    year_retrieval = [year for year in stopwords_removal if year in years]

    if not (company_retrieval and year_retrieval and keyword_retrieval):
        return "Please include company name, year and financial keyword"

    
    match = dataset[
        (dataset['Company'].str.lower() == company_retrieval[0].lower()) &
        (dataset['year'].astype(str)  == year_retrieval[0])]

    if match.empty:
        return "No data found in the dataset"

    

    col_name = keywords[keyword_retrieval[0]]
    value = match.iloc[0][col_name]

    return f'The total {keyword_retrieval[0]} of {company_retrieval[0].title()} in {year_retrieval[0]} is {value}.'



st.set_page_config(page_title="Financial ChatBot", layout="centered")
st.title("Financial ChatBot")
st.markdown("Ask your Query like: What is the revenue of Apple")

user_input = st.text_input("Enter your query")

if st.button("Ask"):
    if user_input:
        response = get_response(user_input, dataset)
        st.markdown("-------")
        st.markdown(response)
    else:
        st.warning("Please enter a question to continue")
