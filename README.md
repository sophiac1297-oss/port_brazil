# Rumo a junho — Brazilian Portuguese
A static, dependency-free study website targeting June 1, 2027. Includes 16 original graded stories, grammar, translation, listening, speaking prompts, 48 vocabulary entries, spaced repetition and progress backup. This is a starter curriculum, not a complete CEFR course.

## Publish
1. Create a public GitHub repository named `portugues-brasil`.
2. Upload the files in this folder to the repository root and commit.
3. Open Settings > Pages. Under Build and deployment choose Deploy from a branch, main, / (root), then Save.
4. Open the URL shown by GitHub Pages.

## Local use
Open index.html in a modern browser. Brazilian audio requires an installed pt-BR speech synthesis voice. No server or API key is required. Progress stays in browser local storage; export/import from Progress to transfer it. The app does not automatically assess free-form speech or writing. Translation checks accept listed alternatives only and ignore accents.

## Extend
Edit data.js: each story row contains level, title, Portuguese story, English translation, semicolon-separated Portuguese=English=Spanish vocabulary, question, correct answer, two distractors, grammar note, translation prompt, pipe-separated accepted answers. Append rows without reordering existing ones to preserve progress IDs. app.js contains application logic; style.css controls appearance.
