# Data Model: Physical AI and Humanoid Robotics Book Course

This document outlines the key entities and their attributes for the "Physical AI and Humanoid Robotics Book Course" content structure, based on the feature specification.

## Entities

### 1. Course
Represents the entire book or course.

-   **Title** (string, required): The main title of the course (e.g., "Physical AI and Humanoid Robotics").
-   **Description** (string, optional): An overview or abstract of the entire course.
-   **Author** (string, required): The primary author or team responsible for the course content.
-   **Modules** (list of Module objects): Ordered list of modules that comprise the course.

### 2. Module
Represents a major section or part of the course, containing multiple chapters.

-   **Title** (string, required): The title of the module (e.g., "Module 1: Foundations of Robotics").
-   **Description** (string, required): A concise summary of the module's learning scope and objectives.
-   **Order** (integer, required, unique): The sequential position of the module within the course (e.g., 1, 2, 3, 4).
-   **Chapters** (list of Chapter objects): Ordered list of chapters belonging to this module.

### 3. Chapter
Represents a specific lesson or topic within a module.

-   **Title** (string, required): The title of the chapter (e.g., "Chapter 1.1: Kinematics Basics").
-   **Description** (string, required): A concise summary of the chapter's content and specific learning outcomes.
-   **Content** (Markdown text, required): The full body of the chapter, written in Markdown format.
-   **Learning Objectives** (list of strings, optional): Specific, measurable goals for what a learner should achieve by the end of the chapter.
-   **Exercises** (list of Markdown text, optional): Practice problems or assignments related to the chapter's content.
-   **Code Snippets** (list of code blocks, optional): Runnable code examples demonstrating concepts, typically embedded directly within the `Content` Markdown.
-   **Order** (integer, required, unique within module): The sequential position of the chapter within its module (e.g., 1, 2, 3).

## Relationships

-   **Course has many Modules**: A Course entity contains a collection of Module entities.
-   **Module has many Chapters**: A Module entity contains a collection of Chapter entities.

## Notes

-   Content for `Chapter.Content`, `Chapter.LearningObjectives`, and `Chapter.Exercises` will be authored directly in Markdown files within the Docusaurus project structure.
-   The `Order` attribute for Modules and Chapters is crucial for maintaining the progressive learning structure.
