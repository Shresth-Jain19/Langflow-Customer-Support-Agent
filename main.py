import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

BASE_API_URL = "https://api.langflow.astra.datastax.com"
LANGFLOW_ID = os.getenv("LANGFLOW_ID")
APPLICATION_TOKEN = os.getenv("APP_TOKEN")
ENDPOINT = "customer"  # The endpoint name of the flow


def run_flow(message: str) -> str:
    api_url = f"{BASE_API_URL}/lf/{LANGFLOW_ID}/api/v1/run/{ENDPOINT}"
    payload = {"input_value": message, "output_type": "chat", "input_type": "chat"}
    headers = {"Authorization": f"Bearer {APPLICATION_TOKEN}"}
    response = requests.post(api_url, json=payload, headers=headers, timeout=60)
    response.raise_for_status()
    return response.json()["outputs"][0]["outputs"][0]["results"]["message"]["text"]


def main():
    st.title("Customer Support Assistant")

    if not LANGFLOW_ID or not APPLICATION_TOKEN:
        st.error("Set LANGFLOW_ID and APP_TOKEN in a .env file. See the README.")
        st.stop()

    message = st.text_area("Message", placeholder="Ask about an order, a product or our policies...")

    if st.button("Send"):
        if not message.strip():
            st.error("Please enter a message")
            return
        try:
            with st.spinner("Thinking..."):
                st.markdown(run_flow(message))
        except requests.RequestException as error:
            st.error(f"Could not reach Langflow: {error}")
        except (KeyError, IndexError, ValueError):
            st.error("Langflow returned an unexpected response.")


if __name__ == "__main__":
    main()
