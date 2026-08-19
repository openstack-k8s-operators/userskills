import re


def get_assert(output, context):
    text = output.lower()
    checks = {
        "has_yaml_block": r"```yaml|```\s*\n\s*heat_template_version",
        "has_heat_template_version": r"heat_template_version",
        "has_resources_section": r"\nresources:",
        "has_parameters_section": r"\nparameters:",
        "has_description": r"\ndescription:",
    }
    matched = []
    score = 0.0
    for name, pattern in checks.items():
        if re.search(pattern, text):
            score += 0.2
            matched.append(name)
    return {
        "pass": score >= 0.4,
        "score": score,
        "reason": f"Score {score:.1f}/1.0 — matched: {', '.join(matched) or 'none'}",
    }
