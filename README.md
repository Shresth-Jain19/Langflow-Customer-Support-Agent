# 💬 Langflow Customer Support Agent

A customer support chat app built with **Langflow** and **Retrieval-Augmented Generation (RAG)**. A manager agent answers each question with help from two other agents: one for company FAQs and one for order lookups.

---

## 🧠 How It Works

1. **Question**: the user types a message in a small Streamlit app (`main.py`), which sends it to the Langflow flow through the DataStax Langflow API.
2. **ManagerAgent**: decides which agents to use as tools, then writes the final reply.
3. **FAQ agent (RAG)**: retrieves the 4 closest chunks of the company FAQ from Astra DB and answers from them.
4. **OrderLookupAgent**: looks up orders and the products in them from two Astra DB collections.

To load the FAQ, the flow splits `Company_FAQ.pdf` into chunks of up to 1,000 characters and stores them in Astra DB, which creates the embeddings (Astra Vectorize).

---

## 🛠️ Tech Stack

- **Langflow** (hosted on DataStax): the agent flow, exported in `Customer Support.json`
- **Astra DB**: vector search for the FAQ, plus the order and product lookups
- **OpenAI `gpt-4o-mini`**: the model behind all three agents
- **Streamlit**: the chat page
- **Python**, `requests`, `python-dotenv`

---

## 📂 Files

| File | Purpose |
|---|---|
| `Customer Support.json` | The Langflow flow, ready to import |
| `main.py` | Streamlit page that calls the flow |
| `prompts/` | Prompts for the three agents |
| `Company_FAQ.pdf` | Sample FAQ for the RAG step |
| `sample_orders.csv`, `sample_products.csv` | Sample data for order lookups |

---

## 📦 Setup

You need a DataStax account (Langflow and Astra DB) and an OpenAI API key.

```bash
git clone https://github.com/Shresth-Jain19/Langflow-Customer-Support-Agent.git
cd Langflow-Customer-Support-Agent

python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows

pip install -r requirements.txt
```

1. In Astra DB, create three collections: `faq`, `orders` and `products`. Load the two sample CSV files into `orders` and `products`.
2. Import `Customer Support.json` into Langflow. Add your OpenAI key and Astra DB details, upload `Company_FAQ.pdf`, and run the ingestion part of the flow once.
3. In `main.py`, set `LANGFLOW_ID` to your own ID. The app calls the flow by its endpoint name, `customer`.
4. Create a `.env` file with your Langflow application token:

   ```
   APP_TOKEN=your_token_here
   ```

## 🧪 Run the App

```bash
streamlit run main.py
```

---

## ⚠️ Limitations

- The data is a small sample: 5 orders, 8 products and one FAQ document.
- Answers have not been formally evaluated.
