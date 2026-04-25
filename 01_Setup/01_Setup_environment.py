# ============================================================
# NLP SETUP (uv + custom env ".nlp-env" + Jupyter)
# Platform: macOS
# What this reflects: EXACT clean workflow you followed
# ============================================================

# ------------------------------------------------------------
# 1. Initialize project
# ------------------------------------------------------------
# Creates:
# - pyproject.toml (dependency + project config)
# - uv.lock (dependency lock file)
# - basic project structure
'''
uv init nlp
cd nlp
'''
# OR
'''
Go to folder
-> uv init (that's it)
'''

# ------------------------------------------------------------
# 2. Create custom virtual environment (named ".nlp-env")
# ------------------------------------------------------------
# NOTE:
# - uv by default prefers ".venv"
# - but here we intentionally use a custom name
'''
uv venv .nlp-env
'''

# ------------------------------------------------------------
# 3. Activate the environment
# ------------------------------------------------------------
# This ensures all Python + pip operations happen inside ".nlp-env"
'''
source .nlp-env/bin/activate
'''

# After this, terminal should show:
# (.nlp-env) → confirms active environment


# ------------------------------------------------------------
# 4. Install packages INTO this env (IMPORTANT)
# ------------------------------------------------------------
# Since we're NOT using ".venv",
# we MUST use "--active" so uv installs into current env

# Core numerical library
'''
uv add numpy --active
'''

# NLP starter library
'''
uv add nltk --active
'''

# (You can keep adding more later the same way)
# uv add pandas scikit-learn spacy --active


# ------------------------------------------------------------
# 5. Install Jupyter + kernel support
# ------------------------------------------------------------
# Needed to run notebooks inside this environment
'''
uv add jupyter ipykernel --active
'''

# ------------------------------------------------------------
# 6. Register this env as a Jupyter kernel
# ------------------------------------------------------------
# This makes ".nlp-env" appear inside notebook kernel list
'''python -m ipykernel install --user \
    --name=nlp-env \
    --display-name "NLP Env"
'''


# ------------------------------------------------------------
# 7. Launch Jupyter Notebook
# ------------------------------------------------------------
# Using uv run ensures correct environment is used
'''
uv run jupyter notebook
'''

# ------------------------------------------------------------
# 8. Create & connect notebook (UI steps)
# ------------------------------------------------------------
# In browser:
# - Click "New" → "Notebook"
# - Open the notebook
# - Top-right → "Select Kernel"
# - Choose: "NLP Env"


# ------------------------------------------------------------
# 9. Verify environment inside notebook
# ------------------------------------------------------------
import sys
print(sys.executable)
# Should point to: .../.nlp-env/bin/python

import numpy, nltk
print("Setup working ✅")


# ============================================================
# IMPORTANT RULES (VERY IMPORTANT)
# ============================================================

# ✔ Always activate env before working:
# source .nlp-env/bin/activate

# ✔ Always install using:
# uv add <package> --active

# ❌ If you forget "--active":
# uv will silently use ".venv" instead (WRONG env)

# ✔ Your current stack:
# - uv (package + env manager)
# - .nlp-env (custom virtual env)
# - Jupyter kernel linked to this env

# ============================================================
# You're now fully ready to start NLP fundamentals 🚀
# ============================================================