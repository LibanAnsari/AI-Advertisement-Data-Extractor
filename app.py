
import streamlit as st
import os
import json
import base64
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

load_dotenv()

st.set_page_config(page_title="Advertisement Data Extractor", page_icon="📢")

st.title("📢 AI Advertisement Data Extractor")
st.write("Upload an advertisement image and let AI extract its information.")

PROMPT = """
You are an expert advertisement analyst and data extraction system.

Carefully examine this advertisement and understand everything it communicates.

Extract all relevant information visible in the advertisement, including
text, brands, products, services, promotional messages, pricing,
contact information, features, specifications and other meaningful details.

Organize your findings into a comprehensive, logically structured JSON object.
Choose the keys, categories and nesting yourself based on the actual advertisement.

Do not follow a predefined schema or fixed list of fields.
Preserve original wording wherever possible.
Do not invent information or guess unreadable content.
Clearly distinguish missing or uncertain information.

Return valid JSON only.
"""

# Upload image
uploaded_file = st.file_uploader(
    "Upload advertisement image",
    type=["jpg", "jpeg", "png"]
)

# Select model
model_choice = st.selectbox(
    "Select AI model",
    ["NVIDIA Nemotron 3.5 Super VL", "Qwen3-VL 8B"]
)

if uploaded_file:
    image_bytes = uploaded_file.getvalue()
    mime_type = uploaded_file.type or "image/jpeg"

    st.image(image_bytes, caption="Uploaded Advertisement", use_container_width=True)

    if st.button("Extract Advertisement Data", type="primary"):

        try:
            with st.spinner("Analyzing advertisement..."):

                if model_choice == "NVIDIA Nemotron 3.5 Super VL":

                    api_key = os.getenv("OPENROUTER_API_KEY")

                    if not api_key:
                        st.error("OPENROUTER_API_KEY not found in .env file.")
                        st.stop()

                    llm = ChatOpenAI(
                        model="nvidia/nemotron-3.5-super-vl:free",
                        base_url="https://openrouter.ai/api/v1",
                        api_key=api_key,
                        temperature=0,
                        model_kwargs={
                            "response_format": {"type": "json_object"}
                        }
                    )

                    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

                    message = HumanMessage(content=[
                        {"type": "text", "text": PROMPT},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{mime_type};base64,{image_base64}"
                            }
                        }
                    ])

                else:

                    llm = ChatOllama(
                        model="qwen3-vl:8b",
                        temperature=0,
                        format="json",
                        num_ctx=8192
                    )

                    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

                    message = HumanMessage(content=[
                        {"type": "text", "text": PROMPT},
                        {
                            "type": "image",
                            "base64": image_base64,
                            "mime_type": mime_type
                        }
                    ])

                response = llm.invoke([message])

                result = response.content

                if isinstance(result, list):
                    result = "".join(
                        item.get("text", "") if isinstance(item, dict) else str(item)
                        for item in result
                    )

                # Remove Markdown code fences if returned
                result = result.strip()
                if result.startswith("```"):
                    result = result.split("\n", 1)[1].rsplit("```", 1)[0].strip()

                extracted_data = json.loads(result)

            st.success("Advertisement analysis completed!")

            st.subheader("Extracted Advertisement Data")
            st.json(extracted_data)

            st.download_button(
                label="Download JSON",
                data=json.dumps(extracted_data, indent=4, ensure_ascii=False),
                file_name="advertisement_extraction.json",
                mime="application/json"
            )

        except Exception as e:
            st.error(f"An error occurred: {e}")
