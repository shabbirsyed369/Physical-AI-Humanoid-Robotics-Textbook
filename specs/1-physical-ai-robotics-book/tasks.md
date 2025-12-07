# Tasks: Physical AI and Humanoid Robotics Book Course

**Input**: Design documents from `/specs/1-physical-ai-robotics-book/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, quickstart.md

**Tests**: Not explicitly requested in the feature specification for TDD, but structural validation through Docusaurus build/serve commands is included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `docusaurus-site/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic Docusaurus setup.

- [ ] T001 Create Docusaurus project in `docusaurus-site/` using `npx create-docusaurus@latest docusaurus-site classic --typescript`
- [ ] T002 Install Node.js dependencies for Docusaurus in `docusaurus-site/` by running `npm install`
- [ ] T003 Define initial book title in `docusaurus-site/docusaurus.config.js` to "Physical AI and Humanoid Robotics: A Course Book"

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish the core content structure that all user stories depend on.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [ ] T004 Create 4 module directories in `docusaurus-site/docs/` (e.g., `module-1`, `module-2`, `module-3`, `module-4`)
- [ ] T005 Create 3 initial chapter Markdown files within each module, totaling 12 chapters (e.g., `docusaurus-site/docs/module-1/chapter-1.md` to `docusaurus-site/docs/module-4/chapter-3.md`)
- [ ] T006 Configure Docusaurus sidebar navigation in `docusaurus-site/sidebars.js` (or `docusaurus.config.js`) to reflect the 4-module, 3-chapter structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Prospective Learner Explores Course (Priority: P1) 🎯 MVP

**Goal**: A prospective learner can navigate the course website, review the module and chapter outlines, and understand the scope and learning objectives to decide if the course is suitable for their needs.

**Independent Test**: Review the built Docusaurus site in a browser (`npm run start` in `docusaurus-site/`) to confirm module/chapter visibility and correct descriptions. Expected: navigation works, titles and descriptions are visible.

### Implementation for User Story 1

- [ ] T007 [P] [US1] Add YAML front matter (`id`, `title`, `description`) to all 12 chapter files in `docusaurus-site/docs/module-N/chapter-X.md`
- [ ] T008 [US1] Verify Docusaurus builds and serves the site with correct navigation and visible chapter descriptions (run `npm run build` then `npm run serve` in `docusaurus-site/`)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Learner Engages with Content (Priority: P1)

**Goal**: A learner reads through a chapter, understands the concepts, follows code examples, and completes exercises, applying the knowledge gained.

**Independent Test**: A chapter can be tested independently by reviewing its content against the guidelines, verifying code examples are runnable, and ensuring exercises are clear and solvable. Expected: content is clear, accurate, practical, and engaging.

### Implementation for User Story 2

- [ ] T009 [P] [US2] Author detailed content for Chapter 1.1 (`docusaurus-site/docs/module-1/chapter-1.md`), ensuring adherence to constitutional principles for clarity, accuracy, practical examples, ethical considerations, and engagement.
- [ ] T010 [P] [US2] Author detailed content for Chapter 1.2 (`docusaurus-site/docs/module-1/chapter-2.md`), ensuring adherence to constitutional principles.
- [ ] T011 [P] [US2] Author detailed content for Chapter 1.3 (`docusaurus-site/docs/module-1/chapter-3.md`), ensuring adherence to constitutional principles.
- [ ] T012 [P] [US2] Author detailed content for remaining chapters (2.1-4.3) (`docusaurus-site/docs/module-N/chapter-X.md`), focusing on runnable code snippets and progressive learning.
- [ ] T013 [US2] Ensure all chapters include sections for `Learning Objectives` and `Exercises` as defined in `data-model.md`.

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Educator Reviews Course Structure (Priority: P2)

**Goal**: An educator reviews the overall book/course structure, module breakdowns, and content guidelines to assess its suitability for integration into an academic curriculum or professional training program.

**Independent Test**: Review `specs/1-physical-ai-robotics-book/spec.md` and content of a few chapters to verify alignment with the project constitution and educational standards. Expected: content guidelines are consistently applied and the structure supports educational goals.

### Implementation for User Story 3

- [ ] T014 [P] [US3] Conduct a peer review of sample chapter content (`docusaurus-site/docs/module-N/chapter-X.md`) against constitutional principles (Clarity, Accuracy, Practicality, Modularity, Ethics, Engagement).
- [ ] T015 [US3] Perform a technical review of code snippets and technical explanations in selected chapters for accuracy and best practices (`docusaurus-site/docs/module-N/chapter-X.md`).

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Overall site quality, performance, and deployment readiness.

- [ ] T016 [P] Implement Docusaurus search functionality and optimize its configuration.
- [ ] T017 [P] Optimize Docusaurus site for SEO and general web performance (e.g., image optimization, lazy loading).
- [ ] T018 Review and refine overall content consistency, language, and flow across all modules and chapters.
- [ ] T019 Prepare final Docusaurus site build for deployment by running `npm run build` in `docusaurus-site/`.
- [ ] T020 Document deployment steps and hosting instructions in a dedicated `DEPLOYMENT.md` file in the repository root.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion.
  - User stories can then proceed in parallel if multiple content authors are available.
  - Or sequentially in priority order (P1 → P1 → P2).
- **Polish (Final Phase)**: Depends on all desired user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories.
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No direct dependencies on US1, but builds upon the structure established in US1.
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - Relies on content and structure established in US1 and US2 for review.

### Within Each User Story

- Content authoring (e.g., T009-T012) can be parallelized for different chapters/modules.
- Reviews (e.g., T014-T015) can occur in parallel with content authoring, focusing on completed chapters.

### Parallel Opportunities

- All Setup tasks (T001-T003) can run in parallel if independent.
- All Foundational tasks (T004-T006) can run in parallel where file operations are distinct.
- Once Foundational phase completes, User Stories 1 and 2 can conceptually start in parallel if different team members work on site structure/navigation (US1) and initial content authoring (US2).
- Content authoring for multiple chapters (T009-T012) is highly parallelizable.
- Review tasks (T014-T015) can be parallelized.
- Polish tasks (T016-T018) can be run in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T006) (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (T007-T008)
4. **STOP and VALIDATE**: Test User Story 1 independently by serving the Docusaurus site and verifying navigation/structure.
5. Deploy/demo if ready.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready.
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!).
3. Add User Story 2 (initial chapters) → Test independently → Deploy/Demo.
4. Add User Story 3 (review) → Test and integrate feedback.
5. Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers/content authors:

1. Team completes Setup + Foundational together.
2. Once Foundational is done:
   - Developer A: Focus on User Story 1 (Docusaurus structure, navigation, front matter).
   - Content Author B: Begin authoring content for Module 1 (US2).
   - Reviewer C: Begin reviewing initial content against constitutional principles (US3).
3. Stories complete and integrate independently.

---

## Notes

- [P] tasks = different files, no dependencies.
- [Story] label maps task to specific user story for traceability.
- Each user story should be independently completable and testable.
- Verify Docusaurus builds and serves successfully after each major phase.
- Commit after each task or logical group of tasks.
- Stop at any checkpoint to validate story independently.
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence.
