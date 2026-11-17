# Contributing to AgriNex 🌾

Thank you for your interest in contributing to **AgriNex**! This document outlines how to get started, the contribution workflow, and the coding standards we follow.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Commit Message Convention](#commit-message-convention)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Project Structure Overview](#project-structure-overview)

---

## Code of Conduct

By participating in this project, you agree to abide by the [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). Please be respectful and constructive in all interactions.

---

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/AgriNex.git
   cd AgriNex
   ```
3. **Add the upstream remote**:
   ```bash
   git remote add upstream https://github.com/SQUADRON-LEADER/AgriNex.git
   ```

---

## Development Setup

### Python Modules (ML / Streamlit)

```bash
# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows

# Install dependencies for the relevant module
pip install -r CROP-RECOMMENDATION/requirements.txt
pip install -r PLANT-DISEASE-IDENTIFICATION/requirements.txt
```

### Web Application

The `AgriSens-web-app/` is a pure HTML/CSS/JS application — no build step required.  
Simply open `index.html` in a browser or serve it with a static server:

```bash
npx serve AgriSens-web-app/
```

---

## How to Contribute

### Reporting Bugs

1. Search the [existing issues](https://github.com/SQUADRON-LEADER/AgriNex/issues) to avoid duplicates.
2. Open a new issue with the **Bug Report** template.
3. Include: steps to reproduce, expected behavior, actual behavior, screenshots if applicable.

### Suggesting Features

1. Open a new issue with the **Feature Request** template.
2. Describe the use case and why this feature would benefit farmers / end users.

### Submitting Code

1. Create a feature branch from `main`:
   ```bash
   git checkout -b feat/your-feature-name
   ```
2. Make your changes following the coding standards below.
3. Test your changes locally.
4. Commit using the [conventional commits](#commit-message-convention) format.
5. Push and open a Pull Request against `main`.

---

## Commit Message Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) specification:

```
<type>(<scope>): <short summary>
```

| Type       | When to use                                         |
|------------|-----------------------------------------------------|
| `feat`     | New feature                                         |
| `fix`      | Bug fix                                             |
| `docs`     | Documentation changes only                         |
| `style`    | Formatting, whitespace (no logic change)            |
| `refactor` | Code restructuring without feature/bug change       |
| `perf`     | Performance improvement                             |
| `test`     | Adding or updating tests                            |
| `chore`    | Build process, tooling, dependency updates          |

**Examples:**
```
feat(crop-recommendation): add top-5 crop probability chart
fix(disease-detection): correct image normalization range
docs(readme): update deployment instructions
```

---

## Pull Request Guidelines

- Keep PRs focused — one logical change per PR.
- Reference the related issue in the PR description: `Closes #123`.
- Ensure all Streamlit apps run without errors before submitting.
- For ML changes, include a brief note on model performance impact (accuracy, inference time).
- Update `CHANGELOG.md` under the `[Unreleased]` section for your changes.

---

## Project Structure Overview

| Directory | Description |
|-----------|-------------|
| `AgriSens-web-app/` | Main HTML/CSS/JS web application |
| `CROP-RECOMMENDATION/` | Streamlit crop recommendation app + models |
| `PLANT-DISEASE-IDENTIFICATION/` | Streamlit plant disease detection app + CNN model |
| `fertilizer_prediction/` | Fertilizer prediction module |
| `CROP PREDICT/` | React frontend prototype + DNN models |
| `Datasets/` | Raw CSV datasets used for training |

---

## Questions?

Feel free to open a [Discussion](https://github.com/SQUADRON-LEADER/AgriNex/discussions) or reach out via the project's contact page.

Happy farming! 🌱
