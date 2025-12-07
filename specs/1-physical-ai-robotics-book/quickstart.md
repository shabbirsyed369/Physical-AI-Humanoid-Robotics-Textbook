# Quickstart: Physical AI and Humanoid Robotics Book Course Development

This guide provides a quick overview of how to set up the Docusaurus development environment and begin creating content for the "Physical AI and Humanoid Robotics Book Course."

## 1. Prerequisites

Ensure you have the following installed on your system:

-   **Node.js**: Version 18.0 or higher. You can download it from [nodejs.org](https://nodejs.org/).
-   **npm** (Node Package Manager): Usually comes bundled with Node.js.

## 2. Docusaurus Project Setup

Follow these steps to initialize and prepare your Docusaurus project:

1.  **Create a New Docusaurus Project**: Navigate to the root of your repository (`physicalai-humanoid-robotics/`) and run the following command. This will create a `docusaurus-site` directory.

    ```bash
    npx create-docusaurus@latest docusaurus-site classic --typescript
    ```

    -   `docusaurus-site`: This is the name of your Docusaurus project directory.
    -   `classic`: Uses the classic Docusaurus template.
    -   `--typescript`: Initializes with TypeScript support (optional, but recommended).

2.  **Navigate to Project Directory**:

    ```bash
    cd docusaurus-site
    ```

3.  **Install Dependencies** (if not already installed by `create-docusaurus`):

    ```bash
    npm install
    ```

4.  **Start the Development Server**: This will open your site in a browser at `http://localhost:3000`.

    ```bash
    npm run start
    ```

5.  **Build the Static Site**: To generate static HTML, CSS, and JavaScript files for deployment:

    ```bash
    npm run build
    ```

    The built files will be located in the `build/` directory.

## 3. Content Creation Guidelines

Follow the specified 4-module, 3-chapter structure:

1.  **Create Module Directories**: Inside `docusaurus-site/docs/`, create directories for each module (e.g., `module-1`, `module-2`, `module-3`, `module-4`).

    ```bash
    # Example for Module 1
    mkdir -p docusaurus-site/docs/module-1
    ```

2.  **Create Chapter Markdown Files**: Within each module directory, create Markdown (`.md`) files for each chapter (e.g., `chapter-1.md`, `chapter-2.md`, `chapter-3.md`).

    ```bash
    # Example for Chapter 1.1
    touch docusaurus-site/docs/module-1/chapter-1.md
    ```

3.  **Add Front Matter to Chapters**: Each chapter Markdown file MUST start with YAML front matter for Docusaurus to correctly process it. Include at least `id` and `title`.

    ```markdown
    ---
    id: chapter-1-1-kinematics-basics
    title: Kinematics Basics
    description: An introduction to the fundamental concepts of robot kinematics.
    ---

    # Kinematics Basics

    This chapter covers...
    ```

4.  **Configure Sidebar Navigation**: Update `docusaurus-site/docusaurus.config.js` or create/modify `docusaurus-site/sidebars.js` to define the sidebar navigation that reflects the 4-module, 3-chapter structure.

    -   Refer to the [Docusaurus documentation on sidebars](https://docusaurus.io/docs/sidebar) for detailed configuration options.

5.  **Book Title Configuration**: Ensure the `title` field in `docusaurus-site/docusaurus.config.js` is set to the intended book title (e.g., "Physical AI and Humanoid Robotics: A Course Book").

## 4. Content Guidelines (from Constitution)

Remember to adhere to the project constitution's core principles during content creation:

-   **Clarity and Accessibility**: Write clearly, explain jargon.
-   **Technical Accuracy and Rigor**: Ensure factual correctness, provide references.
-   **Practical Application and Examples**: Include runnable code snippets and real-world examples.
-   **Modularity and Progressive Learning**: Build concepts sequentially.
-   **Ethical Considerations**: Integrate discussions on ethical implications.
-   **Engaging and Interactive Content**: Use diagrams, exercises, and engaging language.

By following these guidelines, you can effectively develop the course content within the Docusaurus framework.
