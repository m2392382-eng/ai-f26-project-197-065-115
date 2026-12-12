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


flowchart TD
    A([Student opens chatbot]) --> B[Student enters a question]
    B --> C[Receive and analyse question]
    C --> D[Identify subject and topic]
    D --> E[Search study materials]
    E --> F{Enough relevant information?}

    F -->|Yes| G[Generate clear answer]
    F -->|No| H[Ask student to clarify]
    H --> B

    G --> I{Does student want a quiz?}
    I -->|Yes| J[Generate practice quiz]
    J --> K[Student submits answers]
    K --> L[Evaluate answers and give feedback]
    L --> M[Display results]

    I -->|No| N[Display explanation]
    M --> O([End])
    N --> O

```mermaid
flowchart TD
    A["User starts the agent"] --> B["Perceive: fetch data from website / API / files"]
    B --> C{"Decide: condition or rule?"}
    C -- "Yes" --> D["Act: take action A"]
    C -- "No" --> E["Act: take action B"]
    D --> F["Show / save result"]
    E --> F
```

## Tools and Libraries

| Need              | What we will use                        |
| ----------------- | --------------------------------------- |
| [Getting data]    | [e.g. requests, BeautifulSoup]          |
| [Processing]      | [e.g. Pandas, NumPy]                    |
| [Decision making] | [e.g. rules, a local model, OpenRouter] |
| [Output]          | [e.g. terminal, a file, Pygame window]  |

**How to run it:** [The exact commands someone would type after cloning, for example `pip install -r requirements.txt` then `python main.py`.]

## Constraints Check

- [ ] Runs from a Python script on a local computer
- [ ] Does not use n8n, Zapier, GitHub Actions or a hosting service
- [ ] Setup steps will be in the README and `requirements.txt` is included
- [ ] No API keys are committed (`.env` is in `.gitignore`, `.env.example` is included)
- [ ] Can be shown working in about five minutes

## Plan

| Milestone | Goal                                              | Owner    |
| --------- | ------------------------------------------------- | -------- |
| 1         | [Smallest version that runs end to end]           | [Name]   |
| 2         | [Main feature]                                    | [Name]   |
| 3         | [Second feature or polish]                        | [Name]   |
| 4         | [README, testing on a fresh clone, demo practice] | Everyone |

## Risks

| What could go wrong                     | What we will do about it                      |
| --------------------------------------- | --------------------------------------------- |
| [e.g. the website changes or blocks us] | [e.g. save sample pages locally to demo from] |
| [e.g. we run out of time]               | [e.g. we will cut feature X first]            |

flowchart TD
    A([Student opens chatbot]) --> B[Student enters a question]
    B --> C[Receive and analyse question]
    C --> D[Identify subject and topic]
    D --> E[Search study materials]
    E --> F{Enough relevant information?}

    F -->|Yes| G[Generate clear answer]
    F -->|No| H[Ask student to clarify]
    H --> B

    G --> I{Does student want a quiz?}
    I -->|Yes| J[Generate practice quiz]
    J --> K[Student submits answers]
    K --> L[Evaluate answers and give feedback]
    L --> M[Display results]

    I -->|No| N[Display explanation]
    M --> O([End])
    N --> O

```mermaid
flowchart TD
    A["User starts the agent"] --> B["Perceive: fetch data from website / API / files"]
    B --> C{"Decide: condition or rule?"}
    C -- "Yes" --> D["Act: take action A"]
    C -- "No" --> E["Act: take action B"]
    D --> F["Show / save result"]
    E --> F
```

## Tools and Libraries

| Need              | What we will use                        |
| ----------------- | --------------------------------------- |
| [Getting data]    | [e.g. requests, BeautifulSoup]          |
| [Processing]      | [e.g. Pandas, NumPy]                    |
| [Decision making] | [e.g. rules, a local model, OpenRouter] |
| [Output]          | [e.g. terminal, a file, Pygame window]  |

**How to run it:** [The exact commands someone would type after cloning, for example `pip install -r requirements.txt` then `python main.py`.]

## Constraints Check

- [ ] Runs from a Python script on a local computer
- [ ] Does not use n8n, Zapier, GitHub Actions or a hosting service
- [ ] Setup steps will be in the README and `requirements.txt` is included
- [ ] No API keys are committed (`.env` is in `.gitignore`, `.env.example` is included)
- [ ] Can be shown working in about five minutes

## Plan

| Milestone | Goal                                              | Owner    |
| --------- | ------------------------------------------------- | -------- |
| 1         | [Smallest version that runs end to end]           | [Name]   |
| 2         | [Main feature]                                    | [Name]   |
| 3         | [Second feature or polish]                        | [Name]   |
| 4         | [README, testing on a fresh clone, demo practice] | Everyone |

## Risks

| What could go wrong                     | What we will do about it                      |
| --------------------------------------- | --------------------------------------------- |
| [e.g. the website changes or blocks us] | [e.g. save sample pages locally to demo from] |
| [e.g. we run out of time]               | [e.g. we will cut feature X first]            |
