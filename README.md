# Taller 1 — Laboratorio de Trunk-Based Development (CI/CD + Branch Protection)

**Base documental:** `taller scrum.docx` (Parte 1 — Guía paso a paso)  
**Estudiante / Autor:** Jaider Adrian Candelo Balanta (`candelo02`)  
**Objetivo:** Refactorizar el workflow monolítico `test_and_buil.yaml` hacia `.github/workflows/ci.yaml` separando los jobs `test` y `build_and_push`, configurar reglas de protección en `main` (GitHub Rulesets) y validar el flujo completo mediante Pull Request.

---

## 1. Arquitectura de CI/CD Refactorizada

El pipeline en [`.github/workflows/ci.yaml`](.github/workflows/ci.yaml) implementa el principio de **Trunk-Based Development**:

1. **Job `test` (se ejecuta en todo `push` y `pull_request` hacia `main`):**
   - `permissions: contents: read` (principio de mínimo privilegio).
   - Instala Python 3.11 y dependencias (`requirements.txt`).
   - Ejecuta `ruff check .` (`ruff==0.8.1`).
   - Ejecuta `pytest tests.py`.
2. **Job `build_and_push` (`needs: test`):**
   - Condición: `if: github.ref == 'refs/heads/main' && github.event_name == 'push'`.
   - Nunca se ejecuta en Pull Requests; solo publica la imagen Docker a `ghcr.io` cuando el código ya fue verificado y fusionado a `main`.
   - `permissions: contents: read, packages: write` asignado únicamente a este job.

---

## 2. Flujo paso a paso para validar

### Paso 1 & 2 — Refactorización del Workflow CI
```bash
git mv .github/workflows/test_and_buil.yaml .github/workflows/ci.yaml
git add .github/workflows/ci.yaml
git commit -m "refactor(ci): separar job de test y build_and_push; build_and_push solo corre en push a main"
git push origin main
```

### Paso 3 — Configuración de Ruleset en `main`
Consultar detalle completo en [`RULESET_CONFIG.md`](RULESET_CONFIG.md). Reglas requeridas (verificar su aplicación remota):
- **Ruleset Name:** `main` | **Enforcement status:** `Active`
- **Target branches:** Include default branch (`main`) / Include by pattern (`main`)
- **Require a pull request before merging:** Required approvals = `1`
- **Require status checks to pass before merging:** Required check = `test` (GitHub Actions) + `Require branches to be up to date before merging`
- **Block force pushes:** Activado

### Paso 3.1 — Verificación de Branch Protection con PR
```bash
git checkout -b test/verificar-branch-protection
echo "# prueba de branch protection" >> main.py
git add main.py
git commit -m "test: verificar que el ruleset bloquea merge directo"
git push origin test/verificar-branch-protection
```
1. Al crear el PR, el job `test` se ejecuta y pasa, mientras `build_and_push` aparece como `Skipped` (correcto en PR).
2. El Ruleset bloquea el merge sin aprobación (`Merging is blocked — At least 1 approving review is required`).
3. Solo tras una aprobación real se puede fusionar a `main`. Un bypass requiere autorización expresa y evidencia; la fusión local previa no demuestra un PR remoto.
4. El push resultante a `main` dispara `test` y luego `build_and_push` hacia `ghcr.io`.
5. Limpieza posterior al merge confirmado:
```bash
git checkout main
git pull origin main
git branch -D test/verificar-branch-protection
git push origin --delete test/verificar-branch-protection
```

---

## 3. Ejecución Local de Verificación

```bash
python -m pip install -r requirements.txt ruff==0.8.1
python -m ruff check .
python -m pytest tests.py
```
