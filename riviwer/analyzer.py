# analyzer.py

import tempfile
import subprocess
import autopep8
from radon.complexity import cc_visit


# -----------------------------
# CLEAN PYLINT OUTPUT
# -----------------------------
def clean_pylint_output(output):

    cleaned = []

    for line in output.splitlines():

        # Skip unwanted lines
        if (
            line.startswith("*")
            or line.startswith("-")
            or "rated at" in line
            or not ":" in line
        ):
            continue

        parts = line.split(":", 4)

        if len(parts) >= 5:

            message = parts[4].strip()

            # Remove pylint error code
            final_message = " ".join(message.split(" ")[1:])

            cleaned.append(final_message)

    return cleaned


# -----------------------------
# CLEAN FLAKE8 OUTPUT
# -----------------------------
def clean_flake8_output(output):

    cleaned = []

    for line in output.splitlines():

        parts = line.split(":", 3)

        if len(parts) >= 4:

            message = parts[3].strip()

            # Remove flake8 error code
            final_message = " ".join(message.split(" ")[1:])

            cleaned.append(final_message)

    return cleaned


# -----------------------------
# MAIN ANALYZER
# -----------------------------
def analyze_code(code):

    results = {}

    # Create temporary file
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".py"
    ) as temp:

        temp.write(code.encode())

        temp_path = temp.name

    # -----------------------------
    # PYLINT ANALYSIS
    # -----------------------------
    pylint_result = subprocess.run(
        ['pylint', temp_path],
        capture_output=True,
        text=True
    )

    results['pylint'] = clean_pylint_output(
        pylint_result.stdout
    )

    # -----------------------------
    # FLAKE8 ANALYSIS
    # -----------------------------
    flake_result = subprocess.run(
        ['flake8', temp_path],
        capture_output=True,
        text=True
    )

    results['flake8'] = clean_flake8_output(
        flake_result.stdout
    )

    # -----------------------------
    # COMPLEXITY ANALYSIS
    # -----------------------------
    complexity = cc_visit(code)

    results['complexity'] = []

    for item in complexity:

        results['complexity'].append({
            'function': item.name,
            'complexity': item.complexity
        })

    # -----------------------------
    # AUTO CORRECTED CODE
    # -----------------------------
    corrected_code = autopep8.fix_code(code)

    results['corrected_code'] = corrected_code

    return results