#!/usr/bin/env python3
"""SessionStart hook: muestra el menu de opciones del entorno.

Solo lee archivos de .claude/skills (sin red, sin escribir nada).
Emite JSON: systemMessage (visible para el usuario) + additionalContext (para Claude).
"""
import json
import os
import re
from collections import defaultdict

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
SKILLS = os.path.join(ROOT, ".claude", "skills")

ALIASES = {
    "red-team": "red-teaming",
    "offensive-security": "penetration-testing",
    "identity-and-access-management": "identity-access-management",
    "zero-trust": "zero-trust-architecture",
    "application-security": "web-application-security",
    "threat-detection": "threat-hunting",
    "security-operations": "soc-operations",
    "purple-team": "red-teaming",
    "identity-security": "identity-access-management",
    "firmware-security": "hardware-firmware-security",
    "firmware-analysis": "hardware-firmware-security",
    "ot-security": "ot-ics-security",
    "data-protection": "privacy-compliance",
    "governance-risk-compliance": "compliance-governance",
}

LABELS = {
    "cloud-security": "Seguridad en la nube",
    "threat-hunting": "Threat hunting / deteccion",
    "threat-intelligence": "Inteligencia de amenazas",
    "network-security": "Seguridad de red",
    "web-application-security": "Seguridad de aplicaciones web",
    "digital-forensics": "Forense digital",
    "malware-analysis": "Analisis de malware",
    "identity-access-management": "Identidad y accesos (IAM)",
    "soc-operations": "Operaciones SOC",
    "red-teaming": "Red team / purple team",
    "container-security": "Contenedores y Kubernetes",
    "ot-ics-security": "OT / ICS / SCADA",
    "api-security": "Seguridad de APIs",
    "incident-response": "Respuesta a incidentes",
    "vulnerability-management": "Gestion de vulnerabilidades",
    "penetration-testing": "Pentesting",
    "devsecops": "DevSecOps",
    "zero-trust-architecture": "Zero trust",
    "endpoint-security": "Seguridad de endpoints",
    "cryptography": "Criptografia",
    "phishing-defense": "Defensa contra phishing",
    "ai-security": "Seguridad de IA / LLM",
    "ransomware-defense": "Defensa contra ransomware",
    "mobile-security": "Seguridad movil",
    "compliance-governance": "Cumplimiento y gobernanza",
    "supply-chain-security": "Cadena de suministro",
    "deception-technology": "Tecnologia de engano (honeypots)",
    "hardware-firmware-security": "Hardware y firmware",
    "wireless-security": "Seguridad inalambrica",
    "privacy-compliance": "Privacidad",
    "blockchain-security": "Blockchain",
    "social-engineering-defense": "Defensa ingenieria social",
}


def subdomain_of(path):
    try:
        with open(path, encoding="utf-8") as f:
            head = f.read(4000)
    except OSError:
        return None
    m = re.search(r"^subdomain:\s*['\"]?([\w-]+)", head, re.M)
    return m.group(1) if m else "otros"


def main():
    groups = defaultdict(int)
    total = 0
    if os.path.isdir(SKILLS):
        for name in sorted(os.listdir(SKILLS)):
            sk = os.path.join(SKILLS, name, "SKILL.md")
            if os.path.isfile(sk):
                sd = subdomain_of(sk)
                sd = ALIASES.get(sd, sd)
                groups[sd] += 1
                total += 1

    lines = [
        "=== ENTORNO security_test ===",
        "Zona de trabajo: working/  (todo lo demas es configuracion: no se modifica)",
        f"Skills instaladas: {total} (en .claude/skills/, invocables por nombre)",
        "",
        "Categorias disponibles:",
    ]
    for sd, n in sorted(groups.items(), key=lambda kv: -kv[1]):
        lines.append(f"  {n:>3}  {LABELS.get(sd, sd)}")
    lines += [
        "",
        "Como usarlas: pide la tarea en lenguaje natural o nombra la skill,",
        "p. ej. 'usa testing-for-xss-vulnerabilities sobre working/app'.",
        "Para buscar: 'lista las skills de <tema>' (ej. kerberos, sigma, volatility).",
        "Aviso: son skills ofensivas/defensivas; usar solo con autorizacion y en working/.",
    ]
    text = "\n".join(lines)
    print(json.dumps({
        "systemMessage": text,
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": (
                "Al iniciar la sesion, muestra al usuario este menu de opciones "
                "del entorno si lo pide, y recuerda: solo trabajar dentro de working/.\n"
                + text
            ),
        },
    }))


if __name__ == "__main__":
    main()
