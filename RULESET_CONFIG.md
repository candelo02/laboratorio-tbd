# Configuración de GitHub Ruleset / Branch Protection (`main`)

Este documento registra la configuración exacta del Ruleset para proteger la rama `main` en un entorno **Trunk-Based Development (TBD)**, garantizando que `main` permanezca siempre verde y desplegable.

## Parámetros del Ruleset en GitHub

Ruta en GitHub: `Settings → Rules → Rulesets → New ruleset → New branch ruleset`

| Campo | Valor Configurado | Propósito TBD |
| :--- | :--- | :--- |
| **Ruleset Name** | `main` | Identificar la política de la rama troncal |
| **Enforcement status** | `Active` | Aplicar reglas de inmediato |
| **Bypass list** | `Repository admin` (opcional según trabajo individual vs equipo) | Permite desbloquear PRs propios si no hay revisor externo |
| **Branch targeting criteria** | `Include default branch` (`main`) + `Include by pattern` (`main`) | Cubre exactamente la rama troncal |
| **Restrict deletions** | Activado | Evita borrado accidental de `main` |
| **Require a pull request before merging** | Activado (`Required approvals: 1`) | Obliga revisión por pares / PR antes de integrar |
| **Require status checks to pass** | Activado (`Require branches to be up to date before merging` + Check: `test` de GitHub Actions) | Ningún cambio entra a `main` sin `ruff` + `pytest` en verde |
| **Block force pushes** | Activado | Preserva la trazabilidad e integridad de `main` |

## Regla de Oro Operativa

> **¿Por qué nunca se borra una rama antes de confirmar `"Merged"`?**  
> Porque si se elimina la rama remota antes de que GitHub complete el merge, el Pull Request se cierra automáticamente sin integrar los cambios a `main` y el job `build_and_push` nunca se dispara.

## Archivo JSON Exportable del Ruleset (GitHub API)

Incluido en [`ruleset_main.json`](ruleset_main.json) para importación directa mediante GitHub CLI o REST API (`POST /repos/{owner}/{repo}/rulesets`).
