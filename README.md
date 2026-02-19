# Polish Term Morphological Analysis for MemoQ QA with Local LLM (Bielik)

![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Introduction

This project addresses a common pain point in terminology management for translation and localization professionals: the need for precise morphological tagging of source terms to enhance the effectiveness of Quality Assurance (QA) tools, particularly within platforms like **MemoQ**.

MemoQ's QA capabilities, especially when checking for the correct usage of terms from a term base, can be significantly improved by marking source terms with specific symbols (`*` or `|`). These symbols indicate how a term behaves morphologically. Manually adding these markings is time-consuming, tedious, and often disliked by translators, leading to inconsistencies.

This tool automates the process of analyzing Polish terms and automatically assigning these crucial morphological tags using a locally run Large Language Model (LLM) — **Bielik-7B-Instruct-v0.1-GGUF**. This approach ensures:

*   **Efficiency:** Eliminates manual tagging, saving valuable time.
*   **Consistency:** Standardizes the tagging process across all terms.
*   **Accuracy:** Leverages a Polish-optimized LLM for nuanced morphological analysis.
*   **Data Privacy:** All processing occurs locally, keeping sensitive data secure and offline.

The goal is to facilitate seamless integration of terms into translation memory (TM) and terminology management (TMG) systems, ultimately leading to higher quality translations and more effective QA checks.

## Features

*   **Automated Morphological Tagging:** Automatically determines and applies specific symbols to Polish terms based on their inflectional patterns.
*   **Local LLM (Bielik):** Utilizes the Bielik-7B-Instruct-v0.1 model (optimized for Polish), running entirely offline using `llama-cpp-python`.
*   **Enhanced MemoQ QA Compatibility:** Generates tags specifically designed to improve the functionality of MemoQ's QA checks for terminology compliance.
*   **Data Privacy & Security:** Operates completely offline, ensuring that no sensitive terminology data leaves your local machine.
*   **Custom Tagging Logic:**
    *   `*` (asterisk): Applied to words with a regular inflection where the stem remains unchanged (e.g., `komputer*`).
    *   `|` (pipe symbol): Used when the stem undergoes morphophonemic changes (vowel/consonant alternations, stem truncation) during inflection (e.g., `prac|a`, `st|ół`, `ps|ies`).
*   **Python-based:** Developed in Python for flexibility and ease of integration.

## How It Works

The core of the system is the **Bielik-7B-Instruct-v0.1** model (in GGUF format), executed locally via the `llama-cpp-python` library. Through meticulous **prompt engineering**, including detailed system instructions and extensive **few-shot examples**, the LLM learns to accurately recognize and classify Polish inflectional patterns.

For each given term (single word or multi-word phrase), the LLM analyzes its morphology and applies either the `*` rule (for regular stems) or the `|` rule (to indicate stem changes), presenting the output in a format directly usable for term base entry.

## Installation & Usage

### Requirements

*   **Python 3.10** (or 3.11/3.12 - **note: versions 3.13+ may cause package compatibility issues**).
*   **Visual Studio Build Tools (for Windows):** Essential for compiling `llama-cpp-python`. Ensure "Desktop development with C++" is installed.
