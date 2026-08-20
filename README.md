# Single-File Script (Recommended for simple files)

uv supports inline script metadata (PEP 723). You declare your dependencies directly inside the simple_rag.py file header. uv will automatically create a temporary environment and run it instantly without any manual setup.

Write you python script with dependencies at the top like this:

# /// script
# dependencies = [
#   "openai",
#   "numpy",
# ]
# ///
# simple_rag.py
import os
...

# Run the script

uv run simple_rag2

# Extras

When you run a standalone script using uv run script.py, uv isolates your package files away from your working directory. It stores downloaded packages and the ephemeral virtual environments inside a centralized global cache directory on your machine.By managing environments centrally, uv ensures that no .venv folders or package files litter your local project folders.

macOS and Linux: ~/.cache/uv

# How to Check and Manage This on Your System

You don't need to manually hunt through your file explorer to find it. uv provides built-in commands to view and maintain this storage space:

1. To find the path

uv cache dir

2. Manage script environment

uv cache prune