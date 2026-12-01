# AI-Powered Advertisement Data Entry System

An AI-powered system that analyzes advertisement images, understands their content, and extracts relevant information into structured JSON for automated data entry.

## 1. Overview

This project explores the use of Vision-Language Models (VLMs) to automate advertisement information extraction.

The system analyzes advertisement images and identifies information such as brands, products, headlines, descriptions, prices, offers, contact details, features, and other visible content.

The model independently determines relevant information and organizes it into JSON without relying on a predefined extraction schema. Missing or uncertain information should be identified rather than invented.

## 2. Dataset

**Dataset:** [AdImageNet – Hugging Face](https://huggingface.co/datasets/PeterBrendan/AdImageNet)

- Original dataset: 9,003 advertisements.
- Selected sample: 50 images.
- Filtering: Minimum height of 200 pixels and maximum aspect ratio of 2.0.
- Random selection using seed 42.

**Note:** AdImageNet primarily contains digital advertisement creatives rather than newspaper scans. This is an initial extraction POC, not a complete validation on newspaper advertisements.

## 3. Models Evaluated

| Model | Implementation | Purpose |
|---|---|---|
| Qwen3-VL 8B | Ollama + LangChain | Local vision-based extraction |
| NVIDIA Nemotron 3.5 Super VL | OpenRouter + LangChain | Cloud-based extraction |

### Qwen3-VL 8B
- Approximately 5.1 GB model size.
- Executed locally using Ollama.
- Tested on two advertisement images.
- Observed processing time: approximately 5–6 minutes per image.

**Qwen3-VL 30B pricing reference:**
- Input: $0.15 per 1 million tokens.
- Output: $0.60 per 1 million tokens.

These are reference rates for the 30B model, not the cost of the locally tested Qwen3-VL 8B model.

### NVIDIA Nemotron 3.5 Super VL
- Accessed through OpenRouter.
- Integrated using LangChain's ChatOpenAI.
- Successfully processed 50 advertisement images.
- Total processing time: 9 minutes 22 seconds.
- Observed API cost: $0.00 using the free endpoint.

**Token usage:** During the 50-image experiment, the OpenRouter dashboard displayed:
- Current-period usage: approximately 71K tokens.
- Dashboard-reported sum: 74.2K tokens.
- Displayed average: 37.1K tokens.
- Displayed minimum: 3.21K tokens.
- Displayed maximum: 71K tokens.

The dashboard figures did not reconcile, so these are reported as displayed usage statistics rather than a verified per-image or exact aggregate token count.

## 4. System Workflow

```text
Advertisement Image
        |
        v
Image Upload / Dataset
        |
        v
Model Selection
(Qwen3-VL / Nemotron)
        |
        v
LangChain Integration
        |
        v
Advertisement Understanding
        |
        v
Structured JSON Extraction
        |
        v
Display / Download JSON
```

The model receives an advertisement image and an open-ended extraction prompt. It independently determines relevant information and generates a JSON response.

## 5. Streamlit Application

A simple Streamlit interface demonstrates advertisement extraction.

**Features:**
- Upload JPG, JPEG, or PNG advertisement images.
- Select between Qwen3-VL 8B and NVIDIA Nemotron 3.5 Super VL.
- Run AI-based advertisement analysis.
- Display extracted information as formatted JSON.
- Download the extracted JSON.

Qwen runs locally through Ollama, while Nemotron is accessed through the OpenRouter API.

Run the application using:

```bash
streamlit run app.py
```

### Streamlit Interface
![Uploaded advertisement](assets/streamlit_app.png)

### Extracted Advertisement Data
![Extracted JSON output](assets/extraction_result.png)

## 6. Output Structure

Batch extraction results are stored in individual folders:

```text
output_nemotron/
│
├── ad_001/
│   ├── original.jpg
│   └── extraction.json
│
├── ad_002/
│   ├── original.jpg
│   └── extraction.json
│
├── ...
│
├── ad_050/
│   ├── original.jpg
│   └── extraction.json
│
└── summary.csv
```

## 7. Technologies Used

- Python and Jupyter Notebook
- Streamlit
- Hugging Face Datasets
- Qwen3-VL 8B
- NVIDIA Nemotron 3.5 Super VL
- Ollama and OpenRouter API
- LangChain
- Pillow and Pandas
- JSON

## 8. Limitations and Future Scope

- Test on actual newspaper advertisement scans.
- Extend evaluation to 200 or more images.
- Support Hindi and other Indian regional languages.
- Integrate OCR tools such as PaddleOCR.
- Compare extraction accuracy against manually verified data.
- Match extracted brands, products, and clients with existing database records.
- Connect extracted information to an automatic data-entry form.
- Add human verification for missing or uncertain information.

The current experiments do not establish measured field-level accuracy or validated regional-language performance. Database matching and automatic form population are not yet implemented.

---

**Project Status:** Initial 50-advertisement extraction POC completed using NVIDIA Nemotron 3.5 Super VL, with preliminary local experimentation using Qwen3-VL 8B. A Streamlit interface supports image upload, model selection, JSON extraction, and download.