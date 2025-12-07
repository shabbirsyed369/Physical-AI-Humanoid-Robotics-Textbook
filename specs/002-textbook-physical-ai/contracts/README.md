# Contracts

This document defines the "API contract" for the content generation script. As this is not a traditional web API, the contract describes the script's command-line interface and its expected inputs and outputs.

## `scripts/generate_chapter.py`

This script is the primary entry point for generating new textbook content.

### Command-Line Interface

```bash
python scripts/generate_chapter.py --module <module_id> [--template <template_name>] [--force]
```

### Arguments

- `--module <module_id>` (string, required)
  - **Description**: Specifies the ID of the module to generate content for (e.g., `01-robotic-nervous-system`). Must match a directory name in `/docs`.
  - **Validation**: The script MUST verify that the `<module_id>` corresponds to a valid module defined in the project structure.

- `--template <template_name>` (string, optional)
  - **Description**: Specifies the name of the chapter template to use for structuring the LLM prompt.
  - **Default**: `global_chapter_template`.

- `--force` (boolean flag, optional)
  - **Description**: If present, the script will overwrite existing section files.
  - **Default**: `false`. The script will skip generating files that already exist.

### Behavior

- **Input**: The script reads the corresponding module section from the `spec.md` to understand the required topics and tools for the chapter.
- **Process**:
  1. It constructs a detailed prompt for the LLM based on the module requirements and the specified template.
  2. It invokes the LLM API to generate the content for each section of the chapter.
  3. It formats the LLM's output into valid Markdown.
- **Output**:
  - The script will create or overwrite `.md` files within the `/docs/<module_id>/` directory.
  - Each file will be named according to the sections defined for that chapter (e.g., `01-overview.md`).
  - The files will contain the generated Markdown content, including Docusaurus frontmatter.
- **Errors**:
  - The script MUST exit with a non-zero status code if the `module_id` is invalid or if the LLM API returns an error.
