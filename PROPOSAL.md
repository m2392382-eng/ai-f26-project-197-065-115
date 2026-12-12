# Project Title

AI Chatbot for Students

## Team

| Roll Number | Full Name | GitHub Username |
|---|---|---|
| 065 | Urooj Fatima | areejfatimah1211-create |
| 115 | Muhammad Siddique | m2392382-eng |
| 197 | Sadia Bibi | sb1922220-ai |
## Idea

**One sentence:** Our AI Chatbot for Students helps students understand difficult topics, answer educational questions, and improve their learning through AI-powered assistance.

**Who uses it and why:** Students use this chatbot when they have difficulty understanding lessons, solving problems, or finding clear explanations. Sometimes students cannot get immediate help from teachers or spend a lot of time searching for answers online. Our chatbot provides quick, simple, and helpful explanations to support their studies.

## Agent Design

**What it perceives (input):** [Where does it get information? A website, files, an API, the user?]

**How it decides:** [Rules, calculations, a model, a search? Be specific.]

**What it does (output / action):** [What does it produce or change?]

### Diagram

### Diagram


```mermaid
flowchart TD
    A["Student opens AI Chatbot"] --> B["Student enters a question"]
    B --> C["AI receives and analyses question"]
    C --> D["Identify subject and topic"]
    D --> E["Search study materials"]
    E --> F{"Enough information available?"}
    F -->|Yes| G["Generate clear answer"]
    F -->|No| H["Ask student to clarify"]
    H --> B
    G --> I{"Student wants a quiz?"}
    I -->|Yes| J["Generate practice quiz"]
    J --> K["Student submits answers"]
    K --> L["Evaluate answers and give feedback"]
    L --> M["Display quiz results"]
    I -->|No| N["Display explanation"]
    M --> O["End"]
    N --> O
```



## Tools and Libraries

| Need              | What we will use                                      |
| ----------------- | ----------------------------------------------------- |
| Getting data      | Student questions and study materials provided by the user |
| Processing       | Python, JSON and text processing                      |
| Decision making  | AI model through OpenRouter API to understand questions and generate answers |
| Output            | Streamlit interface to display answers, explanations and practice quizzes |

**How to run it:** After cloning the repository, run these commands:


## Constraints Check

- [x] Runs from a Python script on a local computer.
- [x] Does not use n8n, Zapier, GitHub Actions or a hosting service.
- [x] Setup instructions will be provided in the README and `requirements.txt` will be included.
- [x] No API keys will be committed (`.env` is in `.gitignore` and `.env.example` is included).
- [x] Can be demonstrated working in about five minutes.


## Plan

| Milestone | Goal                                              | Owner    |
| --------- | ------------------------------------------------- | -------- |
| 1         | Build a basic chatbot that accepts student questions and generates AI responses. | Member 1 |
| 2         | Connect the OpenRouter API and generate clear explanations for academic questions. | Member 2 |
| 3         | Add study material search and practice quiz generation with answer evaluation. | Member 3 |
| 4         | Complete README, requirements.txt, testing on a fresh clone and demo practice. | Everyone |

## Risks

| What could go wrong                     | What we will do about it                      |
| --------------------------------------- | --------------------------------------------- |
| API connection may fail or the API may be unavailable. | Handle errors properly and prepare sample questions and responses for testing. |
| AI may generate incorrect or confusing answers. | Test different questions and remind students to verify important information. |
| We may run out of time to complete all features. | Build the basic chatbot first and reduce extra features if necessary. |
| API costs or usage limits may become a problem. | Use a free or low-cost API option and limit unnecessary requests. |
| API keys may accidentally be exposed. | Store API keys in `.env`, add `.env` to `.gitignore` and include `.env.example`. |
