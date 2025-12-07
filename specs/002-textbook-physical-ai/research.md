# Research & Decisions

This document records the key decisions made during the planning phase for the textbook generation feature.

## 1. Content and Site Framework

- **Decision**: Use **Docusaurus v2** as the framework for the textbook website.
- **Rationale**: Docusaurus is a modern static site generator built with React, specifically designed for content-rich documentation sites. It provides excellent defaults for versioning, search, and navigation, which are critical for a textbook. It uses Markdown for content, which is easy to generate programmatically. The user explicitly mentioned "using docusaurus" in the prompt.
- **Alternatives considered**:
  - **MkDocs**: A popular Python-based static site generator. Rejected because Docusaurus offers more modern features and a better UI out of the box.
  - **Custom React/Next.js site**: Rejected as it would require significant effort to build core features (navigation, search, etc.) that Docusaurus provides for free.

## 2. Content Generation Workflow

- **Decision**: A Python script (`scripts/generate_chapter.py`) will be responsible for interacting with an LLM to generate chapter content.
- **Rationale**: A dedicated script allows for precise control over the prompts sent to the LLM, ensuring that the generated content adheres to the global chapter template and other constraints defined in the spec. It also enables easy integration into a larger automated workflow (e.g., a CI/CD pipeline).
- **Alternatives considered**:
  - **Manual copy-pasting from an LLM**: Rejected because it's error-prone, time-consuming, and makes it difficult to enforce consistency at scale.

## 3. Project Structure

- **Decision**: A standard Docusaurus project layout will be used. Generated Markdown files will be placed in the `/docs` directory, organized by module.
- **Rationale**: Adhering to the standard Docusaurus structure ensures that all framework features work as expected without custom configuration. It also makes the project immediately familiar to anyone who has worked with Docusaurus before.
- **Alternatives considered**: None. Deviating from the standard structure provides no benefits and would only add complexity.
