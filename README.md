## Forage - GenAI Job Simulation powered by BGCX

# Financial-Chatbot

This chatbot is a "Financial query assistant" built using "Streamlit" and powered by data from a structured Excel file containing financial figures (e.g., revenue, income, assets) for major companies like Microsoft, Apple, and Tesla for the years 2020, 2021, and 2022.



## How It Works:

* Users type natural language queries (e.g., *"What is the income of Apple in 2021?"*).
* The chatbot:

  1. Tokenizes and removes common English stopwords.
  2.  Extracts three key components from the query:
          * Company name (e.g., Microsoft)
          * Year (e.g., 2022)
          * Financial keyword (e.g., revenue)
  3. Maps keywords like `"revenue"` or `"cash flow"` to their respective column names in the dataset.
  4. Looks up the corresponding value and returns a readable answer.


## Predefined Queries It Understands

* “What is the revenue of Microsoft in 2022?”
* “Show me assets of Tesla for 2021.”
* “Tell me the cash flow of Apple in 2020.”
* “How much income did Apple make in 2021?”

You can use the following keywords:
* `revenue`, `income`, `assets`, `liabilities`, `cash flow`

And the following companies:
* `Microsoft`, `Apple`, `Tesla`

Years accepted:
* `2020`, `2021`, `2022`


 ## Limitations :

 * Only supports three companies and three years as defined in the dataset.
* Queries must mention all three components: company, year, and financial term.
* No fuzzy matching: misspellings like “Microsft” or “revenu” will not work.
* Cannot handle conversational context (e.g., follow-up questions like "What about 2021?").

* Only supports three companies and three years as defined in the dataset.
* Queries must mention all three components: company, year, and financial term.
* No fuzzy matching: misspellings like “Microsft” or “revenu” will not work.
* Cannot handle conversational context (e.g., follow-up questions like "What about 2021?").

## 💬 Contact
Created  by **Inzeera Z**  
Pre-final year B.Tech | Artificial Intelligence & Data Science  
📬 [LinkedIn](https://www.linkedin.com/in/inzeera-z-32741330a/) • 🐙 [GitHub](https://github.com/InzeeraZakariah)

If you found this useful or are working on similar challenges, feel free to connect!


