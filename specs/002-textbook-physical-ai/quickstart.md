# Quickstart Guide

This guide provides instructions on how to set up the local development environment and run the textbook generation process.

## 1. Prerequisites

- Node.js v18 or later
- Python 3.10 or later
- An API key for the configured Large Language Model (LLM)

## 2. Environment Setup

1.  **Clone the repository.**

2.  **Install Docusaurus dependencies:**
    ```bash
    npm install
    ```

3.  **Set up the LLM API Key:**
    Create a `.env` file in the root of the project and add your API key:
    ```
    LLM_API_KEY="your-api-key-here"
    ```
    The generation script (`scripts/generate_chapter.py`) will load this key from the environment.

## 3. Local Development

1.  **Start the Docusaurus development server:**
    ```bash
    npm run start
    ```
    This will launch a local server, typically at `http://localhost:3000`. The site will automatically reload as you make changes to the content in the `/docs` directory.

2.  **Run the content generation script:**
    To generate a new chapter, run the Python script from the root of the repository.

    **Example:** Generate the chapter for the "Robotic Nervous System" module.
    ```bash
    python scripts/generate_chapter.py --module 01-robotic-nervous-system
    ```

3.  **View the results:**
    Once the script finishes, the new Markdown files will appear in the `/docs/01-robotic-nervous-system/` directory. The local development server will automatically reload, and you can navigate to the new chapter in your browser.

## 4. Building the Site

To create a production-ready build of the static site:
```bash
npm run build
```
The output will be placed in the `/build` directory.
