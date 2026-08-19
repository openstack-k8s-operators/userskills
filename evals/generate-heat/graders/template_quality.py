import re


def get_assert(output, context):
    text = output.lower()
    user_input = context.get("vars", {}).get("user_input", "")

    if "3-tier" in user_input or "3 tier" in user_input:
        return _check_complex_stack(text)
    elif "nova server" in user_input and "network port" in user_input:
        return _check_pseudo_yaml(text)
    else:
        return _check_simple_server(text)


def _check_simple_server(text):
    checks = {
        "has_nova_server": r"os::nova::server",
        "has_neutron_port": r"os::neutron::port",
        "has_cinder_volume": r"os::cinder::volume",
        "has_fixed_ip": r"192\.168\.24\.100",
        "has_volume_size_20": r"(?:size|volume_size).*20|20.*(?:size|volume)",
    }
    return _run_checks(checks, text, per_check=0.2)


def _check_pseudo_yaml(text):
    checks = {
        "has_nova_server": r"os::nova::server",
        "has_neutron_port": r"os::neutron::port",
        "has_cinder_volume": r"os::cinder::volume",
        "has_security_group": r"os::neutron::securitygroup",
        "has_port_22_or_ssh": r"port_range_min:\s*22|ssh",
    }
    return _run_checks(checks, text, per_check=0.2)


def _check_complex_stack(text):
    checks = {
        "has_multiple_servers": False,
        "has_subnet": r"os::neutron::subnet",
        "has_floating_ip": r"os::neutron::floatingip",
        "has_cinder_volume_50": r"(?:size|volume_size).*50|50.*(?:size|volume)",
        "has_router": r"os::neutron::router",
    }

    matched = []
    score = 0.0

    server_count = len(re.findall(r"os::nova::server", text))
    if server_count >= 3:
        score += 0.2
        matched.append("has_multiple_servers")

    for name, pattern in checks.items():
        if pattern is False:
            continue
        if re.search(pattern, text):
            score += 0.2
            matched.append(name)

    return {
        "pass": score >= 0.5,
        "score": min(score, 1.0),
        "reason": f"Score {score:.1f}/1.0 — matched: {', '.join(matched) or 'none'}",
    }


def _run_checks(checks, text, per_check=0.2):
    matched = []
    score = 0.0
    for name, pattern in checks.items():
        if re.search(pattern, text):
            score += per_check
            matched.append(name)
    return {
        "pass": score >= 0.5,
        "score": min(score, 1.0),
        "reason": f"Score {score:.1f}/1.0 — matched: {', '.join(matched) or 'none'}",
    }
