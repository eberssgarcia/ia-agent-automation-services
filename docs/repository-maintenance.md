# Mantenimiento del repositorio

[Volver al README](../README.md)

**Objetivo.** Revisar, versionar y compartir cambios sin perder archivos locales ni publicar datos privados. Se necesitan Git y acceso al repositorio. Para publicar se requiere autorización de escritura.

## 1. Entender el estado

Git registra instantáneas (commits). Una rama apunta al último commit de una línea de trabajo. El índice reúne lo que incluirá el siguiente commit. Un archivo rastreado ya está en el índice. Un archivo nuevo puede quedar sin seguimiento o coincidir con una regla de exclusión.

Desde la raíz inspecciona antes de modificar.

```sh
git status -sb
git branch -vv
git fetch origin
git ls-files
git ls-files -ci --exclude-standard
git status --ignored --short
```

`git fetch` actualiza referencias remotas y conserva el contenido de trabajo. Si hay cambios locales, revísalos antes de cambiar de rama. `main` proporciona el workflow programado. `feature/develop` contiene el framework que ese workflow descarga. Revisa especialmente los cambios de código que podrían ejecutarse con Secrets.

## 2. Preparar una propuesta de cambio

Con el árbol limpio, parte de la revisión compartida de desarrollo. Por ejemplo, para mejorar la instalación utiliza una rama corta.

```sh
git switch feature/develop
git pull --ff-only origin feature/develop
git switch -c docs/installation-review
```

1. Edita la guía, comprueba enlaces y ejecuta las [pruebas pertinentes](test-execution.md). Si Git rechaza el avance rápido, inspecciona `git log --oneline --left-right HEAD...origin/feature/develop` antes de reconciliar las ramas.
2. Prepara solo los archivos revisados. Comprueba el contenido en el índice y excluye cualquier dato sensible.
3. Tras validar, crea el commit. Publica solo con autorización.

```sh
git diff -- docs/getting-started.md
git add -- docs/getting-started.md
git diff --cached --check
git diff --cached
git commit -m "docs: clarify installation checks"
git push -u origin docs/installation-review
```

4. En GitHub abre un Pull Request con base `feature/develop` y compara la rama nueva. Incluye alcance, comandos, resultados y limitaciones. Para integrar desarrollo en `main` prepara otro PR y revisa **todos** los cambios acumulados. Evita force push y fusiones automáticas.

## 3. Separar fuentes y archivos generados

Conserva los POM, Java, features, datos sintéticos, configuraciones públicas, CP, matrices, definiciones de agente, Skills, plantillas, workflows y guías. [El archivo de exclusiones](../.gitignore) aparta compilación, cachés, informes, logs, ZIP de ejecución y secretos locales. `.env.example` se puede versionar solo con ejemplos inocuos. Revisa la configuración compartida de VS Code por archivo.

```sh
git check-ignore -v automation/api/target/karate-reports/karate-summary.html
git ls-files -- automation/api/target/
git ls-files -- automation/api/src/test/resources/features/
```

El primer comando debe identificar una regla, el segundo no debe listar reportes y el tercero debe listar escenarios. `.gitignore` no cambia el seguimiento previo.

## 4. Corregir el índice sin borrar originales

1. Identifica candidatos con `git ls-files -ci --exclude-standard`. Verifica cada ruta y su origen.
2. Solo si se rastreó por error, retira el archivo concreto del índice. Por ejemplo, para un log generado y previamente rastreado usa `git rm --cached -- automation/api/qa.log`. El archivo permanece en disco. Si no estaba rastreado, omite este paso.
3. Revisa `git diff --cached --name-status` y `git status --ignored --short`. No reconstruyas el índice completo.
4. Ante un secreto expuesto, revoca o rota primero y avisa al responsable. Revisa accesos y copias. Ignorar o retirar el archivo actual no elimina versiones históricas. Cualquier intervención sobre el historial requiere coordinación y autorización.

Fuentes oficiales de [gitignore](https://git-scm.com/docs/gitignore), [git rm](https://git-scm.com/docs/git-rm) y [Pull Requests](https://docs.github.com/en/pull-requests).
