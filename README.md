# security_test — Entorno de ciberseguridad para Claude

Entorno de trabajo diseñado para ser usado por **Claude (Claude Code)**. Contiene un catálogo de **818 skills de ciberseguridad** (ofensivas y defensivas) y una zona de trabajo acotada (`working/`). Cada skill es una herramienta para **una tarea específica**: la skill de seguridad solo verifica seguridad y nada más; la de forense solo hace forense, etc.

## Tabla de Contenidos

1. [Tecnologías utilizadas](#tecnologías-utilizadas)
2. [Características](#características)
3. [Requisitos](#requisitos)
4. [Instalación](#instalación)
5. [Configuración](#configuración)
6. [Cómo ejecutar el proyecto](#cómo-ejecutar-el-proyecto)
7. [Ejemplos de uso](#ejemplos-de-uso)
8. [Explicaciones breves de cada módulo](#explicaciones-breves-de-cada-módulo)
9. [Solución de Problemas](#solución-de-problemas)
10. [Notas Adicionales](#notas-adicionales)

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| **Claude Code** (CLI / extensión de VS Code) | Agente que consume las skills |
| **Agent Skills** (`SKILL.md` con frontmatter YAML) | Formato de cada capacidad |
| **Python 3** | Hook de inicio (`menu.py`) y scripts auxiliares de las skills (`scripts/agent.py`) |
| **JSON** | `settings.json` (hooks) y `skills-lock.json` (control de versiones de skills) |
| **Markdown** | Documentación de skills y referencias |
| Marcos de referencia | MITRE ATT&CK, NIST CSF, OWASP, CIS Benchmarks, etc. (citados en los metadatos de las skills) |

Origen de las skills: repositorio de GitHub `mukul975/Anthropic-Cybersecurity-Skills` (licencia Apache-2.0).

## Características

- **818 skills** organizadas en 31 categorías (nube, threat hunting, SOC, forense, malware, pentesting, IAM, Kubernetes, OT/ICS, APIs, respuesta a incidentes, etc.).
- **Una skill = una tarea**: cada una tiene un alcance acotado y no debe salirse de él.
- **Zona de trabajo aislada**: Claude solo debe trabajar dentro de `working/`; el resto del proyecto es configuración y no se modifica.
- **Menú automático al iniciar sesión** (hook `SessionStart`) con el conteo de skills por categoría.
- **Versiones fijadas** mediante `skills-lock.json` (commit y hash de cada skill).
- Cada skill incluye instrucciones (`SKILL.md`), referencias, scripts y, en algunos casos, plantillas (`assets/`).
- Seis skills incluyen además una versión en español (`SKILL.es.md`).

## Requisitos

- Linux, macOS o Windows con Bash/WSL.
- [Claude Code](https://claude.com/claude-code) instalado (CLI o extensión de VS Code).
- **Python 3** (necesario para el hook de inicio y para los scripts de las skills).
- Herramientas propias de cada skill, solo si se usan (por ejemplo `nmap`, `volatility3`, `trivy`, `Burp Suite`, `sqlmap`). Cada `SKILL.md` indica las que necesita.
- **Autorización explícita** sobre cualquier sistema que se analice o pruebe.

## Instalación

1. Clonar o copiar el proyecto en una carpeta local:
   ```bash
   cd /mnt/Desarrollos/Entornos/security_test
   ```
2. Verificar que existe la estructura esperada:
   ```bash
   ls -a            # .claude/  working/  skills-lock.json
   ls .claude/skills | wc -l   # debe mostrar 818
   ```
3. No hay dependencias que instalar para el entorno base. Las herramientas externas se instalan según la skill que se vaya a usar.

## Configuración

Estructura del proyecto:

```
security_test/
├── .claude/
│   ├── settings.json      # Registra el hook SessionStart
│   ├── hooks/menu.py      # Genera el menú de categorías
│   └── skills/            # 818 skills (una carpeta por skill)
├── skills-lock.json       # Versiones y hashes de las skills
└── working/               # ÚNICA zona de trabajo
```

- **Hook de inicio**: [.claude/settings.json](.claude/settings.json) ejecuta `python3 -I .claude/hooks/menu.py` al iniciar cada sesión. Es de solo lectura (no usa red ni escribe archivos).
- **Zona de trabajo**: colocar en `working/` el código, logs, capturas, imágenes o artefactos que se quieran analizar. Claude no debe modificar nada fuera de esa carpeta.
- **Categorías**: el menú clasifica cada skill según el campo `subdomain` de su frontmatter; los alias y etiquetas se editan en [.claude/hooks/menu.py](.claude/hooks/menu.py).

## Cómo ejecutar el proyecto

No es una aplicación con proceso propio: es un entorno que Claude consume.

1. Abrir la carpeta del proyecto con Claude Code (terminal: `claude`, o la extensión de VS Code).
2. Al iniciar la sesión aparece el menú con las categorías y el número de skills.
3. Copiar el material a analizar dentro de `working/`.
4. Pedir la tarea a Claude en lenguaje natural o nombrando la skill.

## Ejemplos de uso

```text
usa testing-for-xss-vulnerabilities sobre working/app
```
```text
lista las skills de kerberos
```
```text
analiza working/captura.pcap con performing-network-traffic-analysis-with-tshark
```
```text
revisa working/terraform con auditing-terraform-infrastructure-for-security
```
```text
audita los workflows en working/.github con securing-github-actions-workflows
```

Buenas prácticas:
- Una petición = una skill = una tarea. Si se pide "solo seguridad", Claude solo verifica seguridad: no refactoriza ni cambia funcionalidad.
- Indicar siempre la ruta dentro de `working/`.

## Explicaciones breves de cada módulo

### Módulos del entorno

| Módulo | Descripción |
|---|---|
| `.claude/settings.json` | Configuración de Claude Code; registra el hook de inicio |
| `.claude/hooks/menu.py` | Cuenta skills por categoría y muestra el menú; recuerda trabajar solo en `working/` |
| `.claude/skills/` | Catálogo de skills |
| `skills-lock.json` | Registro de origen, commit y hash de cada skill |
| `working/` | Zona de trabajo del usuario y de Claude |

### Anatomía de una skill

```
<nombre-skill>/
├── SKILL.md        # Cuándo usarla, requisitos, flujo y metadatos (MITRE, NIST)
├── references/     # Material de apoyo
├── scripts/        # Scripts auxiliares (p. ej. agent.py)
├── assets/         # Plantillas (solo en algunas)
└── LICENSE         # Apache-2.0
```

### Categorías de skills (cantidad aproximada)

| Categoría | Nº | Categoría | Nº |
|---|---|---|---|
| Seguridad en la nube | 66 | Gestión de vulnerabilidades | 25 |
| Threat hunting / detección | 65 | Pentesting | 23 |
| Operaciones SOC | 63 | DevSecOps | 18 |
| Inteligencia de amenazas | 52 | Zero trust | 18 |
| Seguridad de apps web | 46 | Seguridad de endpoints | 17 |
| Seguridad de red | 43 | Criptografía | 16 |
| Forense digital | 41 | Defensa contra phishing | 15 |
| Identidad y accesos (IAM) | 40 | Seguridad de IA / LLM | 14 |
| Análisis de malware | 39 | Seguridad móvil / Ransomware | 13 c/u |
| Red team / purple team | 36 | Cumplimiento y gobernanza | 11 |
| Contenedores y Kubernetes | 33 | Cadena de suministro | 8 |
| OT / ICS / SCADA | 29 | Hardware, Honeypots, Privacidad, Blockchain, Inalámbrica, Ing. social | 1–6 |
| Seguridad de APIs | 28 | Respuesta a incidentes | 26 |

## Solución de Problemas

| Problema | Causa / Solución |
|---|---|
| No aparece el menú al iniciar | Verificar que `python3` esté instalado y que se abrió la carpeta raíz del proyecto; probar `python3 -I .claude/hooks/menu.py` |
| Claude no encuentra una skill | Comprobar el nombre exacto con `ls .claude/skills \| grep <tema>` o pedir "lista las skills de <tema>" |
| El contador no muestra 818 | Alguna carpeta de skill no tiene `SKILL.md`; revisar con `ls .claude/skills/*/SKILL.md \| wc -l` |
| Falta una herramienta (nmap, trivy, etc.) | Instalarla según el `SKILL.md` correspondiente |
| Claude intenta modificar archivos fuera de `working/` | Recordarle la regla: solo se trabaja en `working/` |
| Una skill se sale de su tarea | Pedir explícitamente que se limite al alcance de la skill |

## Notas Adicionales

- **Uso ético y legal**: muchas skills son ofensivas (explotación, C2, phishing, cracking). Úsalas **solo con autorización expresa** y sobre sistemas propios o en alcance acordado.
- Los archivos del entorno (`.claude/`, `skills-lock.json`) son configuración: no se editan durante el trabajo normal.
- Los archivos descargados o muestras de malware deben analizarse únicamente dentro de `working/` y en entornos aislados.
- La mayoría de las skills están en inglés; solo seis tienen `SKILL.es.md`.
- Licencia de las skills: Apache-2.0 (ver `LICENSE` en cada carpeta).
