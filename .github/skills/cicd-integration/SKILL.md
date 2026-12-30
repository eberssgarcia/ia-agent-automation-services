---
name: cicd-integration
description: Configura y valida pruebas continuas REST con GitHub Actions, Maven y Karate, ambientes y suites parametrizados, reportes HTML y notificación SMTP.
---

# Integración continua de Karate

1. Inspeccionar el POM, runner, tags, config y [workflow](../../workflows/daily-api-tests.yml).
   Reutilizar la suite existente. Derivar cambios de escenarios a karate-automation.
2. Consultar la [guía operativa](references/operations.md). Confirmar destino y autorización.
   Bloquear PRD programado, destinos productivos sin autorización y pruebas destructivas,
   de rendimiento o seguridad. Mantener secretos fuera de inputs, logs y reportes.
3. Usar [pipeline.py](../../../automation/ci/pipeline.py) para resolver el evento antes
   de seleccionar el Environment. Mantener listas cerradas y argumentos separados.
4. Generar evidencia con [generate_report.py](../../../automation/ci/generate_report.py)
   y [plantillas](../../../automation/ci/templates/). Conservar el fallo de Maven y
   rechazar cero escenarios. Verificar el artefacto saneado incluso tras fallos.
5. Ejecutar las [validaciones locales](../../../automation/api/README.md) con SMTP
   simulado. Revisar sintaxis YAML, valores manuales y programados, códigos y XML.
6. Informar ambiente, suite, total, estado, evidencia y bloqueos. No publicar,
   enviar correo real ni cambiar ajustes remotos sin autorización.
