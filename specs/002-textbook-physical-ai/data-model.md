# Data Model

This document defines the logical data structures for the textbook content.

## 1. Chapter

A `Chapter` represents a top-level module in the textbook. Each chapter corresponds to a directory within the `/docs` folder of the Docusaurus site.

- **Fields**:
  - `id` (string, required): A unique identifier for the chapter (e.g., `01-robotic-nervous-system`).
  - `title` (string, required): The full title of the chapter (e.g., "The Robotic Nervous System (ROS 2)").
  - `sections` (list of `Section`, required): An ordered list of sections that make up the chapter.
- **Representation**:
  - A directory in `/docs`.
  - A `_category_.json` file within the directory defines the title and navigation order.

## 2. Section

A `Section` represents a single page or a subsection within a chapter.

- **Fields**:
  - `id` (string, required): A unique identifier for the section (e.g., `01-overview`).
  - `title` (string, required): The full title of the section (e.g., "Overview of ROS 2").
  - `content` (string, required): The full Markdown content of the section.
  - `frontmatter` (object, required): Metadata for the Docusaurus page, including `id` and `title`.
- **Representation**:
  - A single `.md` file within a chapter directory (e.g., `/docs/01-robotic-nervous-system/01-overview.md`).

## Example Structure

```
docs/
└── 01-robotic-nervous-system/      <-- Chapter (id: 01-robotic-nervous-system)
    ├── _category_.json             <-- Chapter (title: "The Robotic Nervous System (ROS 2)")
    ├── 01-overview.md              <-- Section (id: 01-overview, title: "Overview")
    └── 02-nodes-and-topics.md      <-- Section (id: 02-nodes-and-topics, title: "Nodes and Topics")
```
