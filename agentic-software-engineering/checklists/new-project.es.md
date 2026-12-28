# Checklist: proyectos nuevos y pull requests

[English](new-project.md) | [Español](new-project.es.md) · [Índice](../README.es.md)

Copiar esta lista a un plan de proyecto o plantilla de PR. Marcar los puntos que no apliquen con su motivo; no omitir silenciosamente un control relevante. Adaptar las verificaciones al riesgo del proyecto.

## Preparación del proyecto

- [ ] Definir problema, usuarios, casos de uso, alcance, exclusiones, riesgos y definición de terminado.
- [ ] Definir responsabilidades de módulos, dueño lógico, contratos y dependencias permitidas.
- [ ] Agregar README y AGENTS.md breve con convenciones, invariantes, comandos de prueba y límites.
- [ ] Establecer ramas, versionado, protección de secretos y permisos.
- [ ] Preparar pruebas unitarias de dominio, pruebas de integración de límites y smoke tests del flujo principal.
- [ ] Configurar CI con pruebas, lint, análisis de tipos, seguridad y build relevantes en cada PR.
- [ ] Definir identificación de releases, verificación de artefactos, firma cuando corresponda y validación posterior al merge.
- [ ] Definir límites de autorización. Los cambios sensibles, publicación, datos reales y operaciones irreversibles requieren decisión humana.
- [ ] Establecer métricas iniciales de entrega (duración de CI, tasas de fallos y retrabajo, defectos y tiempo hasta una entrega validada).

## Cada cambio

- [ ] Vincular requisito y criterios de aceptación; mantener el PR enfocado y con un dueño lógico.
- [ ] Verificar la rama base actual y coordinar cambios que se superpongan.
- [ ] Para un bug, reproducirlo y agregar una prueba de regresión cuando sea práctico.
- [ ] Comprobar casos límite y recuperación: archivos inválidos, operación sin conexión, errores de almacenamiento y reintentos, según corresponda.
- [ ] Validar autorización, aislamiento de datos y efectos secundarios con datos sintéticos o de prueba autorizados, cuando aplique.
- [ ] Ejecutar pruebas y checks relevantes sobre el commit final. Registrar qué se ejecutó y qué no.
- [ ] Obtener revisión independiente del diff final; resolver hallazgos sin evadir controles.
- [ ] Obtener la aprobación requerida antes del merge o de cualquier acción con consecuencias importantes.

## Release y seguimiento

- [ ] Confirmar el commit integrado, resultados de workflows y procedencia del artefacto.
- [ ] Validar la versión desplegada o el build instalado mediante el flujo principal de usuario, incluida la plataforma objetivo cuando aplique.
- [ ] Verificar compatibilidad, persistencia, recuperación e identidad de firma cuando corresponda.
- [ ] Registrar riesgos restantes y escenarios no verificados; no presentar como probado un flujo que no se ejecutó.
- [ ] Convertir hallazgos recurrentes de revisión en reglas automatizadas apropiadas.
- [ ] Revisar métricas de entrega y ajustar el proceso; evitar optimizar únicamente por cantidad de PR.

Flujo sugerido: requisito → cambio enfocado → pruebas → revisión independiente → aprobación → merge → verificación.

Fuente y fundamento: [caso de estudio Grok Android](../case-studies/grok-android.es.md).
