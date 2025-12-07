# This script will be used to generate textbook chapters.
# The logic will be filled in according to the tasks in tasks.md.

import os
import argparse
import re
import requests
import google.generativeai as genai
from dotenv import load_dotenv

GLOBAL_CHAPTER_TEMPLATE = """
You are an expert technical writer and educator, tasked with writing a chapter for a university-level textbook titled "Physical AI & Humanoid Robotics".

Your writing style must be clear, technically accurate, and academic. Do not use conversational language.

The chapter you are writing is: "{chapter_title}"
It covers the following topics and tools: {topics_and_tools}

To aid in your writing, please use the following retrieved documentation as a primary source of truth. Do not reference information outside of this context.
--- BEGIN RETRIEVED DOCUMENTATION ---
{retrieved_documentation}
--- END RETRIEVED DOCUMENTATION ---

Please generate the full, detailed Markdown content for the following section of the chapter: "{section_title}"

Follow these structural guidelines for the section:
1.  **Overview**: Start with a brief introduction to the section's topic, based on the retrieved documentation.
2.  **Core Concepts**: Explain the fundamental principles and theories in detail, drawing heavily from the provided context.
3.  **Technical Foundations**: Describe the underlying technology and how it works.
4.  **Systems/Tools**: Discuss the specific tools mentioned and their roles, as described in the documentation.
5.  **Examples**: Provide practical, real-world examples or code snippets found in the documentation.
6.  **Challenges**: Discuss common challenges or limitations mentioned in the documentation.
7.  **Summary**: Conclude with a brief summary of the key takeaways.

Generate only the Markdown content for the "{section_title}" section. Do not add the section title as a heading; the filename will serve as the title.
"""

def slugify(text: str) -> str:
    """Converts a string into a URL-friendly slug."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text).strip('-')
    return text

def fetch_context_for_section(section_title: str) -> str:
    """
    Simulates fetching documentation for a section from an external source,
    like the 'context7 mcp server' or a GitHub repository.

    Args:
        section_title: The title of the section to fetch context for.

    Returns:
        The retrieved documentation as a string.
    """
    print(f"--- Fetching context for section: {section_title} ---")
    # This is a placeholder. In a real scenario, this function would
    # make a client call to the 'context7 mcp server' or use a function
    # like the 'fetch_github_documentation' example provided.
    # For now, we return a dummy context.
    return f"This is placeholder documentation retrieved for '{section_title}'. A real implementation would connect to a data source to get up-to-date information."

def get_module_details(module_id: str) -> dict:
    """
    Parses the spec.md file to find the details for a given module.

    Args:
        module_id: The ID of the module (e.g., '01-robotic-nervous-system').

    Returns:
        A dictionary with 'title', 'topics' (raw string), and 'sections' (list).
    """
    spec_path = os.path.join("specs", "002-textbook-physical-ai", "spec.md")
    module_number = module_id.split('-')[0].lstrip('0')

    try:
        with open(spec_path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        raise ValueError(f"Specification file not found at {spec_path}")

    pattern = re.compile(rf"Module {module_number}\s*—\s*([^\n]+)\n(.*?)(?=\n##|\Z)", re.DOTALL | re.IGNORECASE)
    match = pattern.search(content)

    if not match:
        raise ValueError(f"Could not find details for Module {module_number} in {spec_path}")

    chapter_title = match.group(1).strip()
    topics_raw = match.group(2).strip()
    
    sections = [line.strip().lstrip('-* ') for line in topics_raw.split('\n') if line.strip().startswith(('-', '*'))]

    return {
        "title": chapter_title,
        "topics": topics_raw,
        "sections": sections
    }

def configure_api():
    """Configures the generative AI API with the key from .env file."""
    load_dotenv()
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        raise ValueError("LLM_API_KEY not found in .env file or environment variables. Please create a .env file with LLM_API_KEY=<your_key>.")
    genai.configure(api_key=api_key)

def generate_content(prompt: str) -> str:
    """
    Generates content using the configured LLM.

    Args:
        prompt: The prompt to send to the LLM.

    Returns:
        The generated content as a string.
    """
    print(f"--- Sending prompt... ---")
    try:
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"An error occurred during content generation: {e}")
        return f"// ERROR: Could not generate content. {e}"


def save_content(module_id: str, section_id: str, content: str):
    """
    Saves the generated content to a markdown file in the correct directory.

    Args:
        module_id: The ID of the module (e.g., '01-robotic-nervous-system').
        section_id: The ID of the section (e.g., '01-overview').
        content: The markdown content to save.
    """
    dir_path = os.path.join("docs", module_id)
    file_path = os.path.join(dir_path, f"{section_id}.md")

    try:
        os.makedirs(dir_path, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Successfully saved content to {file_path}")
    except IOError as e:
        print(f"Error saving file {file_path}: {e}")

def main():
    """Main function to parse arguments and run the generation process."""
    parser = argparse.ArgumentParser(description="Generate textbook chapters using an LLM.")
    parser.add_argument("--module", type=str, required=True, help="The ID of the module to generate (e.g., '01-robotic-nervous-system').")
    args = parser.parse_args()

    try:
        configure_api()
        print("API configured successfully.")
        print(f"--- Starting content generation for module: {args.module} ---")

        module_details = get_module_details(args.module)
        chapter_title = module_details['title']
        
        print(f"\nFound Chapter: {chapter_title}")
        print(f"Found {len(module_details['sections'])} sections to generate.")

        for i, section_title in enumerate(module_details['sections'], 1):
            print(f"\n--- Processing Section {i}/{len(module_details['sections'])}: {section_title} ---")
            
            # 1. Fetch context for the section
            retrieved_docs = fetch_context_for_section(section_title)

            # 2. Format the prompt with the fetched context
            prompt = GLOBAL_CHAPTER_TEMPLATE.format(
                chapter_title=chapter_title,
                topics_and_tools=module_details['topics'],
                section_title=section_title,
                retrieved_documentation=retrieved_docs
            )
            
            # 3. Generate content
            content = generate_content(prompt)
            
            # 4. Save the content
            section_slug = f"{i:02d}-{slugify(section_title)}"
            save_content(args.module, section_slug, content)
        
        print(f"\n--- Finished content generation for module: {args.module} ---")

    except (ValueError, FileNotFoundError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()