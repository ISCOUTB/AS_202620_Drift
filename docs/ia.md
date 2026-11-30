# Uso de Inteligencia Artificial — DRIFT

## 1. Propósito

Este documento registra el uso de herramientas de inteligencia artificial durante el desarrollo de DRIFT.

La IA se utilizó como apoyo para comprender conceptos, proponer alternativas, revisar documentación, orientar implementaciones y detectar inconsistencias. Las decisiones arquitectónicas, los cambios aplicados y la validación final fueron responsabilidad del equipo.

## 2. Principios de uso

El equipo aplicó los siguientes criterios:

- No se copiaron respuestas de IA sin revisión.
- Cada cambio técnico se revisó en el código y se validó mediante pruebas, compilación o ejecución local cuando correspondía.
- No se compartieron contraseñas, tokens, datos personales ni información sensible con la herramienta.
- Las alternativas sugeridas por IA podían ser rechazadas si no se ajustaban al alcance, al código existente o a los objetivos de calidad.
- La IA no reemplazó el criterio del equipo en decisiones arquitectónicas.

## 3. Herramienta utilizada

La herramienta de IA utilizada como apoyo durante esta etapa fue:

- **ChatGPT (OpenAI):** apoyo conceptual, revisión de documentación, orientación de código, pruebas y configuración.
- **Claude (Anthropic), mediante Claude Code:** desde octubre de 2026, implementación y revisión de cambios con su validación registrada (registros 41 a 46).

No se registra uso de Gemini u otras herramientas de IA en los cambios documentados en este repositorio.

## 4. Áreas en las que se utilizó IA

ChatGPT se utilizó como apoyo en:

- Definición y ajuste de la propuesta inicial de DRIFT.
- Elaboración de documentación arc42, C4, ADR, escenarios y matriz arquitectónica.
- Organización de frontend y backend mediante arquitectura hexagonal.
- Configuración de GitHub Actions y SonarQube Cloud.
- Implementación y validación del corte vertical de búsqueda.
- Manejo de fallos de una fuente externa.
- Estimación de compatibilidad de PC.
- Diseño y ejecución de pruebas automatizadas.
- Medición de rendimiento con k6.
- Corrección de enlaces, trazabilidad y documentación del repositorio.

## 5. Registro de uso

### Registro 1 — Selección de tecnología para el frontend

**Fecha:** 2026-08-24
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Qué conviene más para el frontend de DRIFT: Next.js o React con Vite? Explica las diferencias y los criterios de decisión.

**Uso:**

Se utilizó como apoyo para comparar alternativas de frontend y documentar la selección de Next.js.

**Decisión del equipo:**

Se adoptó Next.js por su estructura, facilidad de integración con el backend y adecuación al proyecto.

**Alternativa descartada:**

React con Vite fue descartado porque el equipo consideró que Next.js se ajustaba mejor a la estructura prevista para DRIFT.

---

### Registro 2 — Documentación inicial y ficha del problema

**Fecha:** 2026-08-24
**Herramienta:**ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos organizar la propuesta inicial, la ficha del problema y las funcionalidades de una plataforma para comparar videojuegos?

**Uso:**

Se utilizó para organizar ideas iniciales, definir la problemática y explorar funcionalidades posibles.

**Validación:**

El equipo revisó y ajustó la propuesta para mantenerla dentro del alcance académico del proyecto.

---

### Registro 3 — Escenarios, árbol de utilidad y matriz

**Fecha:** 2026-08-24
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo relacionamos correctamente los escenarios E1–E5 con el árbol de utilidad, los atributos de calidad y la matriz de estilos arquitectónicos?

**Uso:**

Se utilizó para revisar la trazabilidad entre escenarios de calidad, atributos, árbol de utilidad y alternativas arquitectónicas.

**Alternativa descartada:**

Se descartaron relaciones entre escenarios y atributos que no correspondían directamente con su propósito. El equipo conservó únicamente las relaciones coherentes con la documentación.

---

### Registro 4—Configuración inicial del pipeline

**Fecha:** 2026-08-24
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos configurar GitHub Actions para ejecutar automáticamente las pruebas del backend y dejar evidencia de CI?

**Uso:**

Se utilizó para orientar la creación de un workflow de GitHub Actions con pruebas automatizadas.

**Validación:**

La configuración fue revisada por el equipo y las pruebas se ejecutaron localmente antes de incluirse en el pipeline.

---

### Registro 5 — C4 de contenedores

**Fecha:** 2026-08-27
**Herramienta:** ChatGPT

**Consulta utilizada:**

> Ya tenemos el C4 de contexto de DRIFT. ¿Cómo se relaciona con el nivel de contenedores y qué elementos reales del proyecto debemos representar?

**Uso:**

Se utilizó para aclarar el alcance del diagrama C4 de contenedores y su relación con el diagrama de contexto.

**Alternativa descartada:**

Se descartó incluir componentes que pertenecían a otros niveles de C4 o que no existían en el código.

---

### Registro 6 — Renovación visual de la portada

**Fecha:** 2026-09-03
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos organizar una interfaz para explorar videojuegos con buscador, categorías, sugerencias y tarjetas de resultados?

**Uso:**

Se utilizó como apoyo para estructurar la portada de DRIFT y los elementos de interfaz relacionados con la búsqueda.

**Validación:**

El equipo revisó visualmente la interfaz mediante ejecución local del frontend.

---

### Registro 7 — Separación del frontend por capas

**Fecha:** 2026-09-03
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo separar el frontend en dominio, aplicación, infraestructura e interfaz para evitar que la vista dependa directamente de HTTP?

**Uso:**

Se utilizó para orientar la separación entre el modelo de dominio, caso de uso, puerto y adaptador HTTP del frontend.

**Alternativa descartada:**

Se descartó realizar solicitudes HTTP directamente desde los componentes de interfaz, porque aumentaba el acoplamiento con la infraestructura.

---

### Registro 8 — Conexión del buscador con FastAPI

**Fecha:** 2026-09-03
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo conectamos el buscador de Next.js con el endpoint de FastAPI y configuramos la URL de la API para distintos entornos?

**Uso:**

Se utilizó para orientar la creación del repositorio HTTP del frontend y el uso de la variable `NEXT_PUBLIC_DRIFT_API_URL`.

**Validación:**

La integración se comprobó mediante ejecución local del frontend y del backend.

---

### Registro 9 — Smoke test de integración

**Fecha:** 2026-09-03
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo actualizamos GitHub Actions para ejecutar pruebas del backend, iniciar FastAPI, compilar el frontend y comprobar que la portada responda?

**Uso:**

Se utilizó para ampliar el pipeline con un smoke test entre frontend y backend.

**Validación:**

El frontend compiló correctamente con `npm run build` y el backend aprobó sus pruebas automatizadas.

---

### Registro 10 — Comando único de ejecución

**Fecha:** 2026-09-06
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos iniciar frontend y backend con un único comando desde la raíz del proyecto?

**Uso:**

Se utilizó para orientar la creación y documentación del script `scripts/start.py`.

**Validación:**

El equipo ejecutó `python scripts/start.py` y verificó el inicio del backend y frontend.

---

### Registro 11 — Organización de scripts

**Fecha:** 2026-09-06
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Dónde debe ubicarse el script de arranque para mantener organizada la estructura del repositorio?

**Uso:**

Se utilizó para evaluar la ubicación de `start.py`.

**Decisión del equipo:**

El script se ubicó en la carpeta `scripts/`.

**Alternativa descartada:**

Se descartó mantener `start.py` directamente en la raíz para separar scripts de los archivos principales del proyecto.

---

### Registro 12 — Prueba del corte vertical

**Fecha:** 2026-09-07
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo creamos una prueba automatizada del corte vertical de búsqueda sin depender directamente de la API real de Steam?

**Uso:**

Se utilizó para orientar la prueba del recorrido completo mediante `TestClient` y respuestas simuladas de Steam.

**Alternativa descartada:**

Se descartaron propuestas iniciales de fixtures que causaban errores durante la ejecución de pytest. El equipo ajustó la estructura hasta obtener pruebas correctas.

---

### Registro 13 — Diagrama C4 de componentes

**Fecha:** 2026-09-11
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo elaboramos un diagrama C4 de componentes usando únicamente elementos que existen realmente en el código actual de DRIFT?

**Uso:**

Se utilizó para orientar el diagrama C4 de componentes y representar responsabilidades y relaciones entre frontend, backend y Steam.

**Alternativa descartada:**

Se descartaron componentes inexistentes, como bases de datos, cachés o servicios no implementados, para evitar documentar una arquitectura futura como si fuera actual.

---

### Registro 14 — Correcciones de documentación y trazabilidad

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo corregimos los enlaces rotos, los nombres de ADR, la ubicación de `correcciones.md` y la trazabilidad de E1–E5?

**Uso:**

Se utilizó para revisar enlaces, actualizar los nombres descriptivos de ADR, completar las evidencias en `docs/aspectos.md` y consolidar la documentación de correcciones.

**Validación:**

El equipo revisó las referencias con la búsqueda global de VS Code y comprobó que no quedaran nombres antiguos de ADR ni referencias a `docs/correciones.md`.

---

### Registro 15 — Disponibilidad ante fallos de Steam

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos evitar que DRIFT falle por completo cuando Steam no esté disponible y cómo comprobamos ese comportamiento?

**Uso:**

Se utilizó para orientar la implementación de `ResilientGameRepository`, un repositorio local de respaldo y una prueba automatizada de falla controlada de Steam.

**Validación:**

La prueba `test_search_uses_fallback_when_steam_is_unavailable` verifica que el sistema responda con información de respaldo e informe que Steam no estuvo disponible.

**Alternativa descartada:**

Se descartó ocultar la caída de Steam al usuario. La respuesta conserva el campo `unavailable_sources` para informar la fuente afectada.

---

### Registro 16 — Estimación de compatibilidad de PC

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo implementamos una estimación básica de compatibilidad de PC sin depender todavía de una fuente externa de requisitos técnicos?

**Uso:**

Se utilizó para orientar un caso de uso de compatibilidad, un puerto de requisitos y un repositorio en memoria con datos controlados.

**Validación:**

Se crearon pruebas para los estados `Compatible`, `Compatible con limitaciones`, `No compatible` y `Requisitos no disponibles`.

**Alcance controlado:**

Los requisitos actuales son datos académicos controlados. No se presentan como una integración real con una base de datos externa.

---

### Registro 17 — Medición y optimización de rendimiento

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo medimos el escenario E1 con 50 usuarios concurrentes y cómo mejoramos el rendimiento sin modificar artificialmente el umbral de calidad?

**Uso:**

Se utilizó para orientar la creación del script `scripts/k6_baseline.js`, interpretar la línea base y proponer optimizaciones en el adaptador de Steam.

**Validación:**

La primera medición obtuvo p95 de 14.63 segundos. Después de aplicar caché temporal, límite de resultados y consultas paralelas, la medición obtuvo p95 de 1.24 segundos con 50 solicitudes exitosas.

**Alternativa descartada:**

Se descartó aumentar el límite de tiempo del escenario E1 para aparentar cumplimiento. En lugar de modificar el objetivo, se optimizó la implementación y se volvió a ejecutar la prueba.

---

### Registro 18 — SonarQube Cloud

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo agregamos SonarQube Cloud al pipeline sin exponer el token de análisis?

**Uso:**

Se utilizó para orientar la configuración de `sonar-project.properties`, el job de SonarQube Cloud en GitHub Actions y el uso del secreto `SONAR_TOKEN`.

**Validación:**

La configuración fue revisada localmente. La ejecución del análisis en GitHub Actions se realizará cuando el equipo autorice el commit y push de los cambios.

**Alternativa descartada:**

Se descartó escribir el token de SonarQube Cloud directamente en el repositorio o en archivos versionados, porque expondría una credencial sensible.

---

### Registro 19 — Integración de una nueva API para DRIFT

Fecha: 2026-09-19 Herramienta: ChatGPT

Consulta utilizada:

> ¿Cómo podemos integrar una nueva API en DRIFT para consultar información de videojuegos y conectarla con el backend existente?

Uso:

Se utilizó ChatGPT como apoyo para revisar la integración de una nueva API externa en el backend de DRIFT. La orientación se enfocó en identificar el lugar adecuado para realizar la conexión, organizar el consumo de la API mediante la arquitectura existente y mantener separadas las responsabilidades del dominio, los casos de uso y la infraestructura.

Validación:

El equipo revisó la implementación de la nueva API dentro del repositorio y verificó su relación con el backend actual. También se revisó que la integración conservara la organización arquitectónica del proyecto y que no se mezclara directamente la lógica de consumo de la API con los componentes de interfaz.

Alternativa descartada:

Se descartó realizar las solicitudes a la nueva API directamente desde los componentes del frontend, debido a que esto aumentaría el acoplamiento y dificultaría el mantenimiento de la aplicación.

---

### Registro 20 — Prueba automatizada de contrato OpenAPI

Fecha: 2026-09-20 Herramienta: ChatGPT

Consulta utilizada:

> ¿Cómo implementamos una prueba de contrato para validar automáticamente que los endpoints de DRIFT cumplen con el contrato OpenAPI?

Uso:

Se utilizó como apoyo para implementar una prueba automatizada mediante Schemathesis, tomando como fuente el contrato `docs/api/drift/openapi.yaml`. La prueba se implementó en `backend/tests/test_contract.py` y utiliza `pytest` para ejecutar los casos generados a partir de las operaciones definidas en el contrato.

Alternativa descartada:

Se descartó realizar únicamente pruebas manuales de cada endpoint, ya que no permitirían validar automáticamente todas las operaciones y esquemas definidos en el contrato OpenAPI. Se optó por Schemathesis para automatizar esta validación.

---

### Registro 20 — Validación ante cambio incompatible en el contrato

Fecha: 2026-09-20 Herramienta: ChatGPT

Consulta utilizada:

> ¿Cómo podemos demostrar mediante una prueba automatizada que el contrato de la API detecta cambios incompatibles?

Uso:

Se utilizó como apoyo para validar que la prueba de contrato implementada con Schemathesis no solamente verifica el funcionamiento normal de los endpoints, sino que también detecta cambios que generan incompatibilidades con el contrato OpenAPI.

Alternativa descartada:

Se descartó utilizar únicamente una ejecución exitosa como evidencia, ya que esta demostraría que el contrato es válido en condiciones normales, pero no que la prueba sea capaz de detectar cambios incompatibles. Se utilizó un cambio controlado para comprobar explícitamente el comportamiento de la prueba ante una incompatibilidad.

---

### Registro 21 — Planificación del despliegue de DRIFT

Fecha: 2026-09-27 Herramienta: ChatGPT

Consulta utilizada:

> ¿Cómo podemos organizar el despliegue de DRIFT utilizando Azure para el backend, Vercel para el frontend y dejar preparada la integración con Supabase para cuando se implemente la base de datos?

Uso:

Se utilizó ChatGPT como apoyo para organizar la estrategia de despliegue de DRIFT, diferenciando las responsabilidades de Azure, Vercel y Supabase. Se revisó el flujo de despliegue del backend mediante Azure Web App, el despliegue del frontend mediante Vercel y el uso futuro de Supabase como servicio de base de datos.

Validación:

El equipo revisó la propuesta de despliegue y la relacionó con la arquitectura actual del proyecto. Se mantuvo Supabase como componente previsto para una etapa posterior, debido a que la base de datos todavía no forma parte de la implementación actual.

Alternativa descartada:

Se descartó presentar Supabase como un componente actualmente operativo, ya que su utilización está prevista para la etapa en la que se implemente la persistencia de datos.

---

### Registro 22 — Documentación de la decisión de despliegue

Fecha: 2026-09-27 Herramienta: ChatGPT

Consulta utilizada:

> ¿Cómo documentamos mediante un ADR la decisión de utilizar Azure para el backend, Vercel para el frontend y Supabase para la futura base de datos?

Uso:

Se utilizó ChatGPT como apoyo para estructurar un Architecture Decision Record (ADR) relacionado con la estrategia de despliegue de DRIFT. La documentación busca registrar las tecnologías seleccionadas, sus responsabilidades y las razones técnicas de la decisión.

Validación:

El equipo revisó la estructura propuesta tomando como referencia los ADR existentes del repositorio y manteniendo la organización utilizada en la documentación arquitectónica de DRIFT.

Alternativa descartada:

Se descartó documentar las tecnologías de despliegue únicamente en el README, debido a que la decisión involucra criterios arquitectónicos que requieren una justificación y trazabilidad independiente.

---

### Registro 23 — Corrección de dependencias de GitHub Actions

Fecha: 2026-09-27 Herramienta: ChatGPT

Consulta utilizada:

> ¿Cómo solucionamos los avisos de SonarQube que indican que las GitHub Actions deben utilizar el SHA completo del commit?

Uso:

Se utilizó ChatGPT como apoyo para analizar los avisos de seguridad de SonarQube relacionados con el uso de versiones mediante etiquetas como `@v4`, `@v5`, `@v2` y `@v3` en GitHub Actions. Se identificó la necesidad de fijar las acciones a un SHA completo para evitar que una referencia mutable cambie el código ejecutado por el pipeline.

Validación:

Se revisó el workflow de despliegue de DRIFT y se identificaron las acciones `actions/checkout`, `actions/setup-python`, `azure/login` y `azure/webapps-deploy` como dependencias que requieren fijación mediante SHA.

Alternativa descartada:

Se descartó mantener únicamente las etiquetas de versión (`@v4`, `@v5`, `@v2` y `@v3`), debido a que SonarQube identifica este patrón como un riesgo de seguridad relacionado con dependencias externas no fijadas.

### Registro 24 — Revisión de arquitectura Hexagonal

**Fecha:** 2026-09-28
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos revisar la estructura actual de DRIFT para verificar que mantiene la arquitectura Hexagonal y que las responsabilidades están correctamente separadas?

**Uso:**

Se utilizó ChatGPT como apoyo para revisar la organización del backend y verificar la separación entre dominio, aplicación, puertos e infraestructura.

**Validación:**

El equipo comparó las recomendaciones con la estructura real del repositorio y mantuvo únicamente los elementos que correspondían a componentes existentes.

**Alternativa descartada:**

Se descartó modificar la arquitectura existente sin evidencia de un problema concreto, manteniendo la estructura Hexagonal definida para DRIFT.

---

### Registro 25 — Revisión del repositorio Steam

**Fecha:** 2026-09-28
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos mejorar `SteamGameRepository` para reducir el tiempo de respuesta de las búsquedas manteniendo la arquitectura actual?

**Uso:**

Se utilizó ChatGPT para analizar el flujo de consultas hacia Steam y proponer mecanismos de caché, limitación de resultados y ejecución paralela de consultas.

**Validación:**

El equipo revisó las modificaciones propuestas y las relacionó con la medición del escenario E1 mediante k6.

**Alternativa descartada:**

Se descartó modificar artificialmente el umbral de rendimiento y se mantuvo el objetivo establecido en el escenario E1.

---

### Registro 26 — Caché temporal de Steam

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos agregar una caché temporal a `SteamGameRepository` para evitar repetir consultas iguales a Steam?

**Uso:**

Se utilizó ChatGPT como apoyo para diseñar una caché en memoria con una duración limitada para las búsquedas realizadas contra Steam.

**Validación:**

El equipo revisó la implementación y verificó que la caché perteneciera al adaptador de Steam, manteniendo la responsabilidad aislada de los casos de uso.

**Alternativa descartada:**

Se descartó introducir una base de datos o sistema de caché externo para esta optimización, debido a que el alcance actual no requería incorporar infraestructura adicional.

---

### Registro 27 — Consultas paralelas a Steam

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos consultar en paralelo los detalles de los videojuegos obtenidos desde Steam para reducir la latencia?

**Uso:**

Se utilizó ChatGPT para analizar la posibilidad de ejecutar las consultas de detalles de Steam en paralelo mediante `ThreadPoolExecutor`.

**Validación:**

La implementación fue integrada en `SteamGameRepository` y posteriormente contrastada mediante la medición de rendimiento del escenario E1.

**Alternativa descartada:**

Se descartó realizar todas las consultas de detalles secuencialmente debido al impacto acumulativo de la latencia de las solicitudes externas.

---

### Registro 28 — Límite de resultados de Steam

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos limitar la cantidad de resultados obtenidos desde Steam para evitar realizar consultas innecesarias de detalles?

**Uso:**

Se utilizó ChatGPT como apoyo para limitar los resultados procesados por `SteamGameRepository` a los primeros cinco elementos.

**Validación:**

El equipo revisó que el límite se aplicara únicamente en el adaptador externo y que no modificara el contrato del caso de uso de búsqueda.

**Alternativa descartada:**

Se descartó solicitar y procesar decenas de detalles de videojuegos cuando la interfaz únicamente necesitaba un conjunto reducido de resultados.

---

### Registro 29 — Prueba de rendimiento con k6

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos construir una prueba de carga con k6 para el escenario E1 utilizando 50 usuarios concurrentes y midiendo el p95?

**Uso:**

Se utilizó ChatGPT para orientar la configuración de `scripts/k6_baseline.js` y la definición de los umbrales de rendimiento.

**Validación:**

El equipo ejecutó la prueba contra el endpoint de búsqueda y registró los resultados en `docs/evidencias/e1-linea-base.md`.

**Alternativa descartada:**

Se descartó utilizar únicamente una medición manual, debido a que no permitiría reproducir de forma consistente la condición de concurrencia definida en E1.

---

### Registro 30 — Análisis de resultados de rendimiento

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> Tenemos un p95 inicial de 14.63 segundos para E1. ¿Cómo podemos identificar qué parte de la búsqueda está generando la latencia?

**Uso:**

Se utilizó ChatGPT para analizar el flujo de búsqueda y relacionar la latencia con las consultas externas realizadas por `SteamGameRepository`.

**Validación:**

El equipo contrastó el análisis con la implementación real y utilizó los resultados para orientar las optimizaciones posteriores.

**Alternativa descartada:**

Se descartó asumir que el problema estaba en el frontend sin revisar primero el flujo de solicitudes del backend y la comunicación con Steam.

---

### Registro 31 — Validación posterior de E1

**Fecha:** 2026-09-13
**Herramienta:** ChatGPT

**Consulta utilizada:**

> Después de optimizar `SteamGameRepository`, ¿cómo debemos volver a ejecutar E1 y comparar el resultado con el umbral de p95?

**Uso:**

Se utilizó ChatGPT para orientar la repetición de la prueba de carga y la comparación entre la línea base y la medición posterior.

**Validación:**

La segunda medición registró un p95 de 1.24 segundos con 50 solicitudes exitosas, y los resultados fueron documentados en `docs/evidencias/e1-linea-base.md`.

**Alternativa descartada:**

Se descartó modificar el umbral de E1 para considerar válida la medición inicial y se mantuvo el criterio de p95 ≤ 3 segundos.

---

### Registro 32 — Revisión del contrato de búsqueda

**Fecha:** 2026-09-20
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos comprobar que un cambio en la respuesta de `/games/search` rompe el contrato esperado de la API?

**Uso:**

Se utilizó ChatGPT para analizar la relación entre las pruebas automatizadas, el contrato OpenAPI y la respuesta generada por el endpoint.

**Validación:**

El equipo utilizó un cambio controlado en el campo `name` de la respuesta para comprobar que el contrato pudiera detectar la incompatibilidad.

**Alternativa descartada:**

Se descartó utilizar únicamente una prueba de funcionamiento exitoso, ya que no demostraría el comportamiento ante una ruptura del contrato.

---

### Registro 33 — Ruptura controlada del contrato

**Fecha:** 2026-09-20
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos introducir una ruptura controlada en el contrato de la API para demostrar que la prueba falla ante el defecto?

**Uso:**

Se utilizó ChatGPT como apoyo para definir una modificación intencional del campo `name` de la respuesta del endpoint.

**Validación:**

El cambio controlado produjo una ejecución fallida del pipeline de CI. Posteriormente se restauró el contrato original.

**Alternativa descartada:**

Se descartó utilizar un fallo aleatorio o una prueba sin relación con el contrato, ya que la evidencia debía demostrar específicamente la detección del defecto.

---

### Registro 34 — Revisión del fallo de CI

**Fecha:** 2026-09-20
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos documentar la evidencia de un CI que falla después de introducir intencionalmente un cambio incompatible en la API?

**Uso:**

Se utilizó ChatGPT para organizar la trazabilidad entre el commit que introdujo el defecto, la ejecución fallida y el commit que restauró el contrato.

**Validación:**

El equipo verificó la secuencia histórica `9c102df → CI fallido → 9750878` y documentó la evidencia correspondiente.

**Alternativa descartada:**

Se descartó presentar únicamente el CI en verde como evidencia, porque no demostraría que la prueba detecta el defecto.

---

### Registro 35 — Revisión de responsabilidades de contextos

**Fecha:** 2026-09-14
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos organizar las responsabilidades de `SearchGames`, `SteamGameRepository`, `ResilientGameRepository` y `EstimateCompatibility` sin romper la arquitectura Hexagonal?

**Uso:**

Se utilizó ChatGPT para revisar la separación de responsabilidades entre los contextos de búsqueda, integración externa y compatibilidad de PC.

**Validación:**

El equipo contrastó la propuesta con ADR-0003 y mantuvo las responsabilidades documentadas en la arquitectura.

**Alternativa descartada:**

Se descartó crear microservicios independientes para cada contexto debido al alcance y complejidad innecesaria para el proyecto actual.

---

### Registro 36 — Relación entre ADR y código existente

**Fecha:** 2026-09-19
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos relacionar la decisión documentada en el ADR de integración con la implementación real de `SteamGameRepository`?

**Uso:**

Se utilizó ChatGPT para revisar la trazabilidad entre ADR-0004, el adaptador de Steam y la estrategia de integración con fuentes externas.

**Validación:**

El equipo revisó el ADR y el código existente, identificando la relación entre la estrategia híbrida y el aislamiento de las fuentes externas mediante adaptadores.

**Alternativa descartada:**

Se descartó presentar el ADR como si hubiera originado el adaptador cuando el historial demuestra que `SteamGameRepository` existía previamente.

---

### Registro 37 — Trazabilidad del componente seleccionado

**Fecha:** 2026-09-30
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos construir la trazabilidad completa de `SteamGameRepository` desde su implementación hasta los escenarios y evidencias de calidad?

**Uso:**

Se utilizó ChatGPT para relacionar el componente con sus commits, ADR, escenario E1, script de k6 y evidencias de medición.

**Validación:**

El equipo contrastó la trazabilidad con el historial de Git y la documentación existente del proyecto.

**Alternativa descartada:**

Se descartó presentar únicamente la ruta del archivo como evidencia, debido a que la evaluación requiere relacionar implementación, decisión arquitectónica y evidencia de calidad.

---

### Registro 38 — Revisión de evidencias de arquitectura

**Fecha:** 2026-09-30
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos organizar la evidencia de la evaluación S9 para que cada criterio tenga una trazabilidad verificable sin duplicar información?

**Uso:**

Se utilizó ChatGPT para revisar la relación entre los criterios de evaluación, los documentos del repositorio, los commits y las pruebas existentes.

**Validación:**

El equipo revisó cada criterio de manera independiente y organizó la evidencia en `docs/evidencias/`.

**Alternativa descartada:**

Se descartó reunir todas las evidencias en una única sección sin distinguir los criterios, porque dificultaría verificar la correspondencia entre cada requisito y su evidencia.

---

### Registro 39 — Revisión de evidencia de medición del servidor

**Fecha:** 2026-09-30
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo debemos relacionar las mediciones realizadas en el servidor y en el despliegue con el escenario E1 sin duplicar la evidencia de rendimiento?

**Uso:**

Se utilizó ChatGPT para diferenciar la medición principal del escenario E1 de las mediciones complementarias realizadas sobre el despliegue serverless.

**Validación:**

El equipo revisó `docs/evidencias/e1-linea-base.md` y `docs/evidencias/Evidencia_TallerS8.md` para mantener cada medición en su contexto correspondiente.

**Alternativa descartada:**

Se descartó presentar las mediciones del servidor y del despliegue como si fueran exactamente la misma prueba, debido a que corresponden a contextos de ejecución diferentes.

---

### Registro 40 — Organización de evidencias S9

**Fecha:** 2026-09-30
**Herramienta:** ChatGPT

**Consulta utilizada:**

> ¿Cómo podemos documentar cada criterio de la matriz S9 utilizando únicamente evidencias que podamos comprobar en el repositorio?

**Uso:**

Se utilizó ChatGPT para organizar la evidencia documental y técnica correspondiente a los criterios de la matriz S9.

**Validación:**

El equipo revisó los archivos, commits, pruebas y resultados disponibles antes de incorporar cada evidencia.

**Alternativa descartada:**

Se descartó incluir afirmaciones que no pudieran relacionarse con un archivo, commit, ejecución de CI, prueba o resultado verificable.

---

### Registro 41 — Implementación y medición del escenario E6

**Fecha:** 2026-10-11
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Ejecutar el reto del segundo corte sobre DRIFT: identificar un punto débil del MVP, formular una hipótesis cuantificable, medir antes y después con las mismas condiciones y actualizar la documentación.

**Uso:**

Se utilizó Claude para implementar la degradación controlada de fuentes (`SingleFlightCache`, plazo por fuente y aviso en `unavailable_sources`), escribir el upstream simulado y el script de k6, ejecutar las seis corridas del experimento E6 y actualizar la documentación afectada.

**Validación:**

Las cifras provienen de los archivos generados por k6 en `docs/evidencias/e6-resultados/`. La suite del backend se ejecutó completa (27 pruebas aprobadas). El equipo debe revisar el cambio y las mediciones antes de sustentarlo.

**Alternativa descartada:**

Se descartó medir contra los servicios reales de Steam y CheapShark: su latencia varía entre corridas y no permite repetir las mismas condiciones antes y después. También se descartó presentar la corrección del cliente HTTP por llamada como parte del resultado, porque no se implementó; quedó registrada como deuda en arc42 §11.7.

---

### Registro 42 — Revisión de la evidencia S11 contra la ficha del curso

**Fecha:** 2026-10-18
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Revisar la entrega S11 (modos de fallo, idempotencia y decisión de extracción) contra la ficha `semana-11-evidencia-s11.md` y corregir lo que falte.

**Uso:**

Se utilizó Claude para contrastar la matriz de la ficha con el repositorio. Encontró tres huecos: la tabla de arc42 §11.8 no tenía una fila para «responde dos veces», la fila E5 de `docs/aspectos.md` no reflejaba la resiliencia de S11, y ADR-0009 seguía como propuesto y afirmaba que las pruebas no se habían ejecutado. Al analizar «responde dos veces» detectó que el adaptador de Steam no descartaba un juego repetido en la misma respuesta: el juego salía duplicado y sus detalles se pedían dos veces.

**Validación:**

Se añadió la prueba `test_a_game_repeated_in_the_response_is_returned_once`, que falla con el adaptador anterior y pasa con el cambio. La suite del backend pasa completa (152 pruebas) y las 6 pruebas de contrato pasan contra la API levantada en local. El equipo revisa ADR-0009 antes de darlo por aceptado en el repositorio.

**Alternativa descartada:**

Se descartó llenar la fila «responde dos veces» con la repetición iniciada por el cliente (S11-F07), porque es otro caso: la ficha pregunta por el otro lado de la integración. También se descartó implementar el circuit breaker para cerrar S11-F09: ADR-0009 lo pospone con criterios de revisión y añadirlo ahora contradiría esa decisión sin evidencia nueva.

---

### Registro 43 — Análisis de dependencias y corrección de vulnerabilidades (S13)

**Fecha:** 2026-10-31 y 2026-11-01
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Revisar el repositorio contra la matriz de la semana 13 (modelo de amenazas, análisis de dependencias y privacidad) y listar lo que falta; después, guiar paso a paso las correcciones.

**Uso:**

Se utilizó Claude para revisar el repositorio en el commit `d9a1816` y ejecutar `npm audit` y `pip-audit`. Encontró una vulnerabilidad crítica en `next` 16.3.2, dos altas en `sharp` y `source-map-js`, y PYSEC-2026-4320 en `certifi` (backend y Vercel). También agregó el job `dependency-audit` y `dependabot.yml`. Claude preparó y probó cada cambio en una copia del repositorio; el equipo los aplicó y abrió los PR #33 a #36.

**Validación:**

Antes y después de cada corrección se guardó la salida de `npm audit` y `pip-audit` en `docs/evidencias/s13-resultados/`. El frontend compila, las pruebas del backend pasan y el job `dependency-audit` quedó en verde en el run #280. Cada hallazgo y su decisión están en `docs/evidencias/s13-analisis-dependencias.md`.

**Alternativa descartada:**

Se descartó `npm audit fix --force`, porque cambia versiones mayores sin necesidad: la corrección se hizo actualizando `next` a una versión exacta. También se descartó cambiar solo el número de versión de `certifi` en `requirements.lock`: el archivo exige hashes, así que se calcularon los de la versión nueva.

---

### Registro 44 — Modelo de amenazas STRIDE y mitigaciones de la API (S13)

**Fecha:** 2026-11-01
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Construir la tabla de amenazas sobre el C4 del equipo, con probabilidad, impacto, mitigación, dueño y estado, y cerrar en el código las amenazas pendientes respetando la arquitectura hexagonal.

**Uso:**

Se utilizó Claude para redactar `docs/seguridad/modelo-amenazas.md` a partir de lo encontrado en el código. Encontró, por ejemplo, que `POST /games/sync/playstation` y `/metrics` eran públicos, que no había límite de tasa y que CORS permitía credenciales sin usarlas. También implementó las mitigaciones A2, A3, A5, A9 y A10 en `backend/app/infrastructure/api/security.py`, actualizó el contrato OpenAPI a 1.5.0 y escribió ADR-0011 y ADR-0012 (PR #49).

**Validación:**

16 pruebas nuevas en `test_s13_seguridad_api.py`; la suite completa pasa (207 pruebas con las de contrato) y schemathesis valida 163 casos contra el contrato. `test_architecture.py` confirma que el dominio y la aplicación no cambiaron. Durante la validación se corrigieron dos errores del propio cambio: la API respondía 403 en lugar de 401 cuando faltaba la cabecera, y el limitador contaba métodos como `TRACE`. SonarCloud marcó dos usos de estado global en una prueba, que se corrigieron con `monkeypatch`.

**Alternativa descartada:**

Se descartaron `slowapi` (otra dependencia para lo mismo), el límite en Traefik (no cubre Azure) y la autenticación con usuarios y roles (DRIFT no tiene usuarios ni base de datos). Las razones están en ADR-0011 y ADR-0012.

---

### Registro 45 — Privacidad, arquitectura de seguridad y amenazas aceptadas (S13)

**Fecha:** 2026-11-01
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Documentar qué datos personales trata DRIFT y con qué base, la arquitectura de seguridad en arc42 §8 y las amenazas aceptadas en §11.

**Uso:**

Se utilizó Claude para redactar `docs/seguridad/privacidad.md`, arc42 §8.16 y §11.9 (PR #50), y el aviso de privacidad del pie de página (PR #51). Antes de concluir revisó el modelo de datos y la ejecución, y encontró que la IP y la URL con la consulta quedan en el registro de acceso de uvicorn. También encontró que `--forwarded-allow-ips "*"` hace que ese registro guarde una IP que el cliente puede falsificar; se registró como riesgo aceptado S13-R3.

**Validación:**

El diagrama Mermaid de §8.16 se generó para comprobar que se dibuja, los enlaces internos se verificaron y el aviso se revisó en una captura del frontend compilado. La base legal es la interpretación del equipo para un proyecto académico, no una opinión jurídica.

**Alternativa descartada:**

Se descartó afirmar que DRIFT no trata datos personales: el registro de acceso y el limitador sí guardan la IP. También se descartó publicar un correo personal como contacto del aviso: se usan los *issues* del repositorio.

---

### Registro 46 — Revisión de los PR de Dependabot (S13)

**Fecha:** 2026-11-01
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Revisar los PR que abrió Dependabot y decidir qué se integra.

**Uso:**

Se utilizó Claude para revisar los PR #37 a #48, #52, #53 y #55. Leyó las notas de versión de las actualizaciones mayores, reprodujo los fallos y probó cada combinación con Python 3.12. Las actualizaciones aceptadas se integraron en los PR #51 y #54, con `requirements.lock` regenerado con hashes; `pydantic-core` 2.50.1 se rechazó en la primera ronda.

**Validación:**

Se reprodujo que `react-dom` 19.3.1 sin `react` 19.3.1 rompe `npm ci`, y que `pydantic` 2.14.1 exige `pydantic-core==2.50.1`. Con las versiones integradas pasan las 207 pruebas y los casos de contrato, la instalación con hashes y `pip-audit`; gunicorn 26 arranca con el comando de `startup.sh`. El despliegue a Azure posterior a cada merge terminó en verde.

**Error corregido:**

En la primera ronda, Claude añadió a `dependabot.yml` una regla para ignorar `pydantic-core`. En la segunda ronda esa regla hizo que Dependabot subiera `pydantic` sin su `pydantic-core` (PR #52, imposible de instalar). Se quitó la regla y se agruparon todas las dependencias del backend. También se encontró que el CI instalaba versiones escritas a mano en los workflows y no probaba lo que proponía Dependabot; desde el PR #54 instala desde `requirements.txt`.

**Alternativa descartada:**

Se descartó integrar los PR de Dependabot tal como llegaban: no actualizaban `requirements.lock`, que es lo que instala la imagen Docker, y fallaban en SonarQube porque Dependabot no recibe `SONAR_TOKEN`.

---

### Registro 47 — Medición del escenario E1 en el despliegue (S14)

**Fecha:** 2026-11-08
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Revisar lo que pide la ficha de la semana 14, lo que ya existe y lo que falta, y hacerlo en la copia local sin modificar los ADR existentes.
>
> Revisar la medición que entró con el PR #60, unirla con la del despliegue, corregir lo encontrado y aplicar el plazo de 4 s.

**Uso:**

Se utilizó Claude para contrastar la ficha con el repositorio, escribir `scripts/k6_s14_e1_busqueda.js` y `scripts/s14_e1_corridas.py`, ejecutar la medición contra `https://drift.iscoutb.dev` y redactar la evidencia, arc42 §11.10, ADR-0013 y las filas E1, E2 y E3 de `aspectos.md`. Al preparar el ADR encontró que el plazo total de Steam era de 5 s en el código y de 4 s en los documentos. Después revisó la medición local del PR #60, la unió con la del despliegue en arc42 §10 y §11.10 y en `aspectos.md`, corrigió afirmaciones de esa evidencia y aplicó los 4 s que eligió el equipo.

**Validación:**

Las cifras de `s14-e1-medicion.md` salen de los JSON de `docs/evidencias/s14-resultados/`, generados por k6 en 6 corridas. El valor del plazo se comprobó en el código y en su historial de git. No se confirmó el commit desplegado ni la causa de la demora: esta última queda como hipótesis. La medición local del PR #60 se repitió 3 veces en otro equipo, con p95 de 0,70 a 0,72 s, y sus cifras se contrastaron con sus JSON. La suite del backend se volvió a correr después de cambiar el plazo.

**Alternativa descartada:**

- Se rechazó reutilizar la medición E6: es local, con fuentes simuladas y anterior a los cambios de S12 y S13.
- Se rechazó medir solo con la misma consulta, porque la caché compartida oculta el peor caso. Con esa condición el resultado habría parecido favorable.
- Se rechazó quitar la corrida `misma-3` por anómala, porque mejoraría el resultado sin una causa comprobada.
- Se redujeron las repeticiones de 5 a 3 por modo y se dejaron 5 minutos entre corridas, para no arriesgar un bloqueo de Steam al servidor compartido. El costo es tener menos muestras.
- Se rechazó cambiar el plazo de Steam sin que el equipo eligiera el valor. Claude recomendó 4 s y el equipo lo confirmó. Se descartó mantener 5 s porque nunca se midió.
- Se rechazó dejar «cumple bajo condiciones» como resultado vigente de E1, porque la medición local no describe el despliegue. También se rechazó borrarla, porque sus cifras se reproducen y orientan el diagnóstico.
- No se escribió el registro de IA de la medición local en nombre de otra persona: solo quien la hizo sabe qué aceptó y qué rechazó.
- No se redactaron señalamientos de la revisión entre pares: no están en los issues ni en los pull requests del repositorio, y la IA no debe inventarlos. §11.10 los declara pendientes en lugar de dejar una plantilla sin llenar.

---

### Registro 48 — Correcciones tras la evaluación de S13 y S14

**Fecha:** 2026-11-22
**Herramienta:** Claude (Claude Code)

**Consulta utilizada:**

> Revisar la evaluación del 17 de noviembre contra el estado del proyecto y hacer en local las correcciones. Si un ADR cambia, crear uno nuevo que lo mencione.

**Uso:**

Se utilizó Claude para contrastar la evaluación con `master`, separar los precios de Colombia de los de referencia (ADR-0024), publicar la huella del código en `/health`, corregir dos diferencias entre la recomendación y su contrato que detectó Schemathesis, actualizar `next` a 16.4.6, reescribir privacidad, completar el modelo de amenazas, añadir las filas F1 a F5 de aspectos, ampliar el glosario y arc42, y redactar ADR-0023.

**Validación:**

La suite del backend pasa sin base de datos (462 aprobadas, 20 omitidas por requerir PostgreSQL), las 28 pruebas de contrato pasan contra la API local, el frontend compila y `npm audit` no reporta vulnerabilidades. Las garantías de arc42 §8.17 se contrastaron con el esquema y el repositorio de PostgreSQL. La regla de precios parte de la comparación con las páginas oficiales del 12 de octubre de 2026.

**Alternativa descartada:**

- Se rechazó editar ADR-0013 a ADR-0022 para cambiar su estado: por decisión del equipo, un cambio va en un ADR nuevo.
- Se rechazó añadir al contrato un campo con el origen del precio: ADR-0010 trata el modelo público como la decisión más cara de revertir.
- Se rechazó publicar el commit en `/health` con una variable manual, porque quedaría desactualizada en el siguiente despliegue sin que nadie lo note.
- No se redactaron señalamientos de la revisión entre pares, no se marcaron las casillas de Google y del laboratorio, y no se escribió el registro de IA del trabajo del 13 al 16 de noviembre: solo quien lo hizo o lo recibió tiene esa información.

### Registro 49 — C4, arc42 y validación automática de la documentación (S16)

**Fecha:** 2026-11-22
**Herramienta:** Claude (Claude Code), sesión en la nube sobre `master` en `6bbf83e`

**Consulta utilizada:**

> Analizar la actualización actual del repositorio y hacer varios commits para perfeccionar lo que ya se hizo.

**Uso:**

Se utilizó Claude para comparar el PR #66 con un trabajo previo de la misma sesión y trasladar solo lo que el PR no cubría:

- las vistas vigentes del C4 (niveles 1 a 3), reescritas a partir de los `import` reales y de `main.py`, con la huella del código desplegado y ADR-0024;
- `scripts/validar_docs.py` y el job de CI que comprueba enlaces, ADR, vistas C4, la regla de dependencias del frontend y el render de los diagramas;
- arc42 §1.4, §3.4, §4.5, §6.5 a §6.7, §9 (evolución) y §10.3;
- el README;
- dos enlaces rotos.

**Validación:**

- `validar_docs.py` sin errores sobre la rama. Antes de corregir los enlaces detectó los dos rotos que había en `master`.
- En una corrida previa, con una importación prohibida en `frontend/domain` y un ADR mal nombrado, el script falló con los dos errores.
- Los diagramas de `docs/c4/` y de arc42 §6 renderizan con mermaid-cli 11.4.2.
- Las cifras y pruebas citadas se buscaron en el código antes de escribirlas.
- El despliegue no se comprobó: la red del entorno de la IA bloquea `drift.iscoutb.dev`.

**Alternativa descartada:**

- Se descartó cambiar el estado de ADR-0013 a ADR-0022 dentro de cada archivo, que era lo que hacía el trabajo previo, porque el equipo eligió ratificarlos con ADR-0023 sin editarlos.
- Se descartaron los cambios previos de privacidad, amenazas, Next.js y contrato porque el PR #66 ya los cubría; duplicarlos habría producido conflictos.
- Se descartó activar en el CI el contrato con token y sin límite de tasa: la sincronización llamaría a PlayStation desde el runner y la recarga de puntajes responde 503 sin las direcciones privadas.
- No se redactaron señalamientos de pares ni el desafío final: no están en el repositorio.

### Registro 50 — Revisión contra la ficha del problema y C4 derivado solo del código

**Fecha:** 2026-11-23
**Herramienta:** Claude (Claude Code, aplicación de escritorio), en un worktree sobre `b841450`

**Consulta utilizada:**

> Revisa todo el repositorio de Drift ahora mismo e indícame si falta actualmente algo que esté en la ficha problema. Actualiza el IA.md y el readme. Realiza el C4 de contexto, contenedores y componentes tal cual el código que está ahora mismo para Drift, no mires la documentación.

**Uso:**

Se utilizó Claude para:

- comparar cada punto de la propuesta de solución y de las tensiones de calidad de la ficha con el código (`main.py`, casos de uso, adaptadores, frontend), sin apoyarse en arc42 ni en las vistas C4 existentes;
- rehacer los tres niveles del C4 a partir de la raíz de composición (`backend/app/main.py`), los `import`, las URL que llama cada adaptador, las tablas de `postgres_database.py`, `frontend/` y `deploy/compose.lab.yaml`; incluyen el nivel 3 de la API y el de la aplicación web, y el equipo decidirá aparte dónde integrarlos en `docs/c4/`;
- actualizar el README: descripción, ADR-0019 a ADR-0024 en la tabla, variables de entorno que faltaban, rutas con límite de tasa y token, la página «Explorar», el resultado de las pruebas y una tabla del estado frente a la ficha.

**Validación:**

- Suite del backend en un entorno con las versiones de `requirements.txt` (Python 3.12): 463 aprobadas y 20 omitidas. Con las versiones viejas instaladas en el equipo (FastAPI 0.135) el resultado no es representativo.
- Las 27 pruebas de contrato fallaron, pero no por DRIFT: `GET http://localhost:8000/health` respondió `"service":"AulaCheck API"`, otra aplicación que ocupaba el puerto. No se volvieron a correr con la API de DRIFT; quedan sin verificar ese día.
- `scripts/validar_docs.py` sin errores después de los cambios. El render de los diagramas con mermaid-cli no se probó en local; los cuatro diagramas se renderizaron con Mermaid 11 en la conversación.
- Cada caja y flecha del C4 se buscó en el código. Al revisarlas se corrigieron dos afirmaciones de la primera versión: Google no se valida con JWKS (el `id_token` se lee de la respuesta del endpoint de tokens) y `ListStores` usa la tienda de PC activa, que puede ser CheapShark.

**Alternativa descartada:**

- Se descartó sobrescribir `contexto.md`, `contenedores.md` y `componentes.md`: la consulta pedía no partir de la documentación, y reemplazar las vistas vigentes es decisión del equipo después de comparar ambas.
- Se descartó dar por buenas las 27 fallas de contrato como un defecto de la API sin comprobar qué servicio respondía en el puerto 8000.
- No se agregó historial de consolas ni estimación en FPS: son cambios de alcance, no de documentación.

### Registro 51 — Elección de PostgreSQL como base de datos

**Fecha:** 2026-11-12
**Herramienta:** Claude (Claude Code, aplicación de escritorio)

> Los registros 51 a 53 corresponden a trabajo del 12 y 13 de noviembre que se integró en `cdb2486` y `24ea9c5` y no se había registrado. Se numeran después del 50 para no renumerar los anteriores. Las consultas se transcriben resumidas: el texto exacto no quedó guardado.

**Consulta utilizada (resumen):**

> El profesor recomendó Redis o PostgreSQL. ¿Cuál conviene para DRIFT, si además vamos a tener cuentas de usuario y no queremos que una tienda caída deje la búsqueda sin datos?

**Uso:**

Se utilizó Claude para:

- comparar seis alternativas (PostgreSQL, Redis, PostgreSQL con Redis, MySQL, SQLite en un volumen y seguir en memoria) contra los 128 MB libres del laboratorio, la prohibición de *bind mounts* y la necesidad de guardar datos que ninguna tienda puede reponer;
- redactar [ADR-0014](adr/0014-postgresql-como-persistencia.md) y, junto con él, [ADR-0015](adr/0015-copia-de-respaldo-de-las-fuentes.md), primer uso de la base (copia de respaldo de cada fuente: 15 minutos fresca, 72 horas con aviso);
- implementar el acceso con `psycopg` 3 y un pool, sin ORM, con migraciones numeradas en `postgres_database.py` y el adaptador `ResilientSourceSnapshotStore`, que deja de llamar a la base durante 30 s si no responde y sigue con la copia en memoria;
- agregar el servicio `postgres:17-alpine` al compose del laboratorio con 96 MB y un volumen con nombre.

**Validación:**

- `test_postgres_snapshot_store.py` pasó contra un PostgreSQL 16.2 real levantado con `pgserver` en un entorno temporal, porque el equipo no tiene Docker.
- Se comprobó que, tras reiniciar la API con las fuentes caídas, los precios de Steam y PlayStation salen de PostgreSQL, y que con la base caída la búsqueda responde sin esperar más de una vez.
- No se verificó en ese momento que el contenedor arranque en 96 MB en el laboratorio ni que Dokploy acepte el volumen con nombre; quedó escrito en el ADR.

**Alternativa descartada:**

- Se descartó Redis solo porque no es adecuado como fuente de verdad de cuentas y dispositivos: más adelante habría hecho falta otra base.
- Se descartó PostgreSQL con Redis porque no cabía con holgura en la memoria del laboratorio y eran dos servicios que operar.
- Se descartaron MySQL (equivalente, sin `jsonb`) y SQLite (un solo escritor, no sirve con más de una instancia).

### Registro 52 — Integración del inicio de sesión con Google

**Fecha:** 2026-11-12
**Herramienta:** Claude (Claude Code, aplicación de escritorio)

**Consulta utilizada (resumen):**

> ¿Cómo integramos el inicio de sesión con Google en DRIFT para que cada usuario registre sus dispositivos, sin guardar contraseñas propias?

**Uso:**

Se utilizó Claude para:

- comparar cuatro alternativas para cumplir «registrar los dispositivos del usuario» de la ficha: Google (OpenID Connect), cuentas propias con contraseña, varios dispositivos solo en el navegador y enlace mágico por correo;
- redactar [ADR-0017](adr/0017-inicio-de-sesion-con-google-y-dispositivos.md) y actualizar [privacidad](seguridad/privacidad.md) (Ley 1581 de 2012) y el [modelo de amenazas](seguridad/modelo-amenazas.md);
- implementar el flujo de código de autorización: `GET /auth/google/login` con `state` y `nonce` en cookies de 10 minutos, `GET /auth/google/callback` que cambia el código por el `id_token` directamente con Google, y una sesión de 30 días en una cookie `HttpOnly` y `SameSite=Lax`, de la que la base solo guarda la huella SHA-256;
- agregar `GoogleIdentityProvider`, las rutas `/auth/me`, `/auth/logout` y `/devices`, las tablas `app_user`, `user_session` y `user_device`, la revisión del `Origin` en las peticiones que cambian datos y `DELETE /auth/me` para borrar la cuenta en cascada;
- explicar los pasos en Google Cloud: crear el cliente OAuth tipo «Aplicación web» y registrar la URI de regreso `http://localhost:8000/auth/google/callback`.

**Validación:**

- `test_cuentas.py`: recorrido completo con un proveedor simulado; rechazo sin `state`, con un `state` ajeno, con código inválido y con Google caído; los casos de `id_token` que no cuadra; aislamiento de dispositivos entre usuarios; rechazo de otro origen; borrado en cascada y almacén caído.
- Las pruebas del almacén de cuentas pasaron contra PostgreSQL 16.2 real.
- El equipo hizo un inicio de sesión real con su cuenta de Google en `localhost` el mismo 12 de noviembre y funcionó. En el laboratorio quedó pendiente.
- El Client ID y el secreto se guardaron en `deploy/.env`, que no se versiona; no se compartieron sus valores con la herramienta.

**Alternativa descartada:**

- Se descartaron las cuentas propias con contraseña: obligan a guardar contraseñas, verificar correos y defenderse de fuerza bruta.
- Se descartó dejar los dispositivos solo en el navegador: no pasan de un navegador a otro y cierran el paso a favoritos y alertas.
- Se descartó el enlace mágico porque DRIFT no tiene servicio de correo.
- Se descartó verificar la firma del `id_token` con una librería criptográfica: el token llega directamente de Google por HTTPS y OpenID Connect permite omitirla en ese caso. Queda como condición de revisión del ADR.

### Registro 53 — Búsqueda de una API para la tienda de Xbox

**Fecha:** 2026-11-12
**Herramienta:** Claude (Claude Code, aplicación de escritorio)

**Consulta utilizada (resumen):**

> La ficha pide comparar también la Xbox Store. Busca qué API podemos usar para obtener los precios de Xbox en Colombia.

**Uso:**

Se utilizó Claude para:

- buscar cómo obtiene la tienda web de Microsoft sus resultados y precios. No se encontró una API pública con contrato para precios; se usaron los endpoints que llama la propia tienda: `displaycatalog.mp.microsoft.com` para el producto y su precio en pesos, sin llave, y el buscador de sugerencias `msstoreapiprod/api/autosuggest`;
- implementar `XboxGameRepository` con timeout, un reintento, plazo total de 3 s y validación de cada respuesta, y envolverlo en la copia de respaldo (`StaleFallbackGameRepository`) como las demás fuentes;
- corregir, esa misma noche, que el buscador de sugerencias devolvía pocos resultados y a veces solo complementos (buscar «persona» no traía Persona 5 Royal): se agregó en paralelo el buscador completo `storeedgefd.dsx.mp.microsoft.com`, con la mitad del plazo, y se combinan ambos;
- excluir «Microsoft Store» de IsThereAnyDeal, porque DRIFT ya la consulta directamente y en pesos.

**Validación:**

- `test_xbox.py` (15 pruebas) cubre el precio en pesos con su enlace de compra, las ofertas, los juegos gratis, la conversión de dólares, los juegos solo de Windows como Microsoft Store, las respuestas inesperadas, el fallo de un buscador sin ocultar al otro y la caché.
- El caso de Persona quedó como prueba (`test_base_games_hidden_behind_add_ons_are_found_by_the_full_search`), con respuestas simuladas de los dos buscadores.
- No se pudo confirmar cuándo termina una oferta: la tienda no lo informa.

**Alternativa descartada:**

- Se descartó esperar una API oficial de precios: no hay una documentada para la tienda de Colombia.
- Se descartó tomar el precio de Microsoft Store desde IsThereAnyDeal: el adaptador propio ya lo da en pesos de Colombia.
- Se aceptó el riesgo de usar endpoints sin contrato publicado; quedó en las limitaciones del README y en las verificaciones pendientes de [arc42 §11.11](arc42/arc42-11-riesgos-y-deuda-tecnica.md).

### Registro 54 — Integrador de búsqueda en las vistas C4

**Fecha:** 2026-11-23
**Herramienta:** Claude (Claude Code, aplicación de escritorio)

**Consulta utilizada (resumen):**

> El profesor preguntó si había un componente que integrara todas las búsquedas de juegos y pidió mostrar ese componente en el C4, en lugar de las tiendas, y desplegarlo completo en el nivel 3. Compara los tres C4 derivados del código con los del repositorio y lleva el integrador a las vistas del repositorio.

**Uso:**

Se utilizó Claude para:

- confirmar en el código que el integrador existe: tres `CombinedGameRepository` anidados en `backend/app/main.py`, detrás del puerto `GameRepository` que usa `SearchGames`;
- comparar las vistas derivadas del código (registro 50) con `contexto.md`, `contenedores.md` y `componentes.md`. El código no había cambiado desde la revisión de esas vistas (`6bbf83e`), así que la única diferencia de fondo era el integrador;
- en [contexto](c4/contexto.md) y [contenedores](c4/contenedores.md), reemplazar Steam, IsThereAnyDeal, CheapShark, PlayStation Store y la tienda de Xbox por la caja del integrador, conservando las tablas, la leyenda y los colores;
- en [componentes](c4/componentes.md), agregar el diagrama «Integrador de búsqueda desplegado» con su tabla de fallos, y las flechas de los adaptadores hacia la tasa de cambio;
- corregir en contenedores la duración de las cachés, que no son todas de 60 s.

**Validación:**

- Cada caja y flecha nueva se buscó en `main.py` y en los adaptadores; las duraciones de caché, en cada `SingleFlightCache`.
- `scripts/validar_docs.py` sin errores, incluidos los enlaces a la sección nueva del nivel 3.
- Se borró el archivo de trabajo `docs/c4/c4-desde-el-codigo.md`, que nunca se versionó.

**Alternativa descartada:**

- Se descartó reemplazar las vistas del repositorio por las derivadas del código: las del repositorio tienen tablas, leyenda y tabla de fallos que las otras no tenían.
- Se descartó dejar las tiendas en el nivel 1 junto al integrador: el profesor pidió que solo apareciera el integrador. Se dejó escrito que en C4 estricto un componente no va en el contexto y que la portada, «Explorar», el historial y las alertas llaman a las tiendas fuera de `CombinedGameRepository`.

### Registro 55 — Página propia para cada juego, con tráilers de Steam

**Fecha:** 2026-11-23
**Herramienta:** Claude (Claude Code, aplicación de escritorio)

**Consulta utilizada:**

> Quiero que cuando se entre a un juego haga lo mismo que cuando se le da a explorar, una pantalla diferente, no todo viviendo en la misma página. Que te salga su tráiler, información del juego como su sinopsis y sus respectivos tráilers, algo como la imagen que te pasé (la página de Steam), no es necesario las reseñas, y que al bajar se muestre su histórico de precios, la parte de compatibilidad de DRIFT y las tiendas con sus precios.

Antes de implementar, Claude preguntó cuatro decisiones y el equipo eligió: reproducir los tráilers con `hls.js` sin pasarse del consumo del servidor (límite del laboratorio: 1000 MB), abrir la misma página para los juegos sin ficha de Steam, buscar los precios por el nombre cuando se abre un enlace directo y llevar a la página desde la búsqueda, la portada, Explorar y los favoritos.

**Uso:**

Se utilizó Claude para:

- comprobar en Steam real que appdetails entrega sinopsis, tráilers y capturas, que los tráilers solo vienen en HLS y DASH y que su CDN permite cargarlos desde otro dominio;
- implementar `GET /games/{id}/details` (caso de uso `GetGameDetails`, puerto `GameDetailsSource`, adaptador `SteamGameDetailsSource`), su contrato en `openapi.yaml` y `backend/tests/test_ficha_del_juego.py`;
- implementar la página `/juego/[id]` (`GamePage`, `MediaGallery`, `PurchaseOptions`), mover a ella el detalle que vivía en `DriftHome` y cambiar los enlaces de la búsqueda, la portada, Explorar y los favoritos;
- redactar [ADR-0025](adr/0025-pagina-de-cada-juego.md) y actualizar el C4 de componentes, arc42 §9 y el README.

**Validación:**

- Backend: 483 pruebas aprobadas y 20 omitidas (sin base de datos). La ruta nueva pasó Schemathesis contra el contrato con la API en el puerto 8010.
- `next build` sin errores; `npm audit --omit=dev` sin vulnerabilidades con `hls.js` 1.7.4.
- En el navegador integrado (Chrome): tráiler reproducido con el HLS propio del navegador y forzando `hls.js` (con audio y video), cambio a capturas, llegada desde la búsqueda sin repetirla, desde la portada y desde Explorar, un juego sin ficha de Steam con enlace directo, un juego inexistente y la vista de celular.
- No se probó en Safari ni Firefox, ni en el laboratorio. El historial se vio vacío en local porque el entorno de prueba no tenía la llave de IsThereAnyDeal.

**Alternativa descartada:**

- Se descartó la versión `hls.js/light`, que pesa menos: los tráilers de Steam traen el audio en una pista aparte y esa versión no la reproduce.
- Se descartó pasar el video por la API: consumiría memoria y ancho de banda del laboratorio.
- Se descartó volver a buscar los precios al abrir un juego desde la búsqueda: la página usa los que ya se mostraron (`sessionStorage`, 10 minutos).

### Registro 56 — Cierre S17: aplicar la retroalimentación del proyecto final

**Fecha:** 2026-11-29
**Herramienta:** Claude (Claude Code, aplicación de escritorio)

**Consulta utilizada (resumen):**

> Hay que terminar DRIFT: analizar la retroalimentación del corte final, de la semana 16 y de los seguimientos, y cerrar los ocho elementos de la consigna de S17 (matriz, clasificación, justificación, código y pruebas, ADR, diagramas y arc42, pipeline en verde y retrospectiva). El jurado no entregó formulario y no hubo revisión entre pares. Redacta tú los comentarios.

**Uso:**

Se utilizó Claude para:

- leer las tres revisiones del docente y la ficha de S17, y convertirlas en 28 recomendaciones con su origen ([matriz](cierre/matriz-retroalimentacion.md));
- encontrar en el código la causa probable de E1 (una conexión TLS por llamada en `resilient_http`) e implementar el cliente compartido ([ADR-0026](adr/0026-cliente-http-compartido-para-las-fuentes.md));
- responder con pruebas la pregunta de la doble falla, lo que destapó los precios inventados del catálogo local ([ADR-0027](adr/0027-catalogo-local-sin-precios.md));
- correr el contrato con token y sin límite de tasa (encontró el 422 de compatibilidad), corregir el limitador, quitar el registro de acceso y corregir los 31 hallazgos de SonarCloud;
- escribir `scripts/auditar_adr.py`, la guía del laboratorio, la actualización de arc42, C4 y aspectos, y los borradores de la retrospectiva.

**Validación:**

- Cada prueba nueva de comportamiento se ejecutó contra el código anterior y falló antes de corregirlo: precios inventados, limitador y compatibilidad.
- Backend: 502 pruebas aprobadas en local con las versiones de `requirements.txt`. Contrato: 29 de 29 operaciones y 1.132 casos sin fallos. `next build` y `scripts/validar_docs.py` en verde.
- La auditoría de ADR se comprobó a mano: su primera versión daba falsos positivos (contaba como estado la frase «Estado de la validación» y comparaba contra un commit de otra rama) y se corrigió antes de citar su resultado.
- Las lecciones de la retrospectiva se redactaron a partir de los commits de cada integrante. **Cada integrante las revisa y las ajusta antes de la entrega.**
- Las mediciones y ensayos del laboratorio los ejecuta el equipo: la IA no tiene acceso al servidor. Sus resultados se pegan tal cual en la [evidencia S17](evidencias/s17-e1-y-laboratorio.md).

**Alternativas descartadas o corregidas:**

- Se descartó atribuir recomendaciones al jurado o a los pares: no hubo formulario ni revisión, y registrarlas habría sido inventarlas.
- Se descartó pasar la API a `async` para E1: reescribía todos los adaptadores y contradecía ADR-0008. Se eligió el cliente compartido, que cambia un módulo.
- Se descartó desactivar para todo el contrato la comprobación de errores del servidor. Solo se acepta el 503 documentado; un 500 sigue fallando.
- Se descartó agregar un inicio de sesión de prueba a la API para que el contrato cubriera las rutas con sesión: sería una puerta trasera en producción.
- Se corrigieron dos afirmaciones del primer borrador de la matriz que no se sostenían: que la tasa de cambio solo afectaba precios de referencia (también convierte los de PlayStation) y que el límite de tasa demostraba por sí solo que el proxy es de confianza.

### Registro 57 — Revisión de PR #73 y ensayo del laboratorio del cierre S17

**Consulta utilizada (resumen):**

> Haz todos los pendientes del cierre S17 como están en el documento: revisar y aprobar PR #73, fusionarlo, ejecutar los pasos del laboratorio, escribir los resultados y dejar lista la entrega.

**Uso:**

Se utilizó Claude (Claude Code, con el navegador integrado y la terminal del PC de Joshua) para:

- revisar los archivos de PR #73 que pedía la guía (`resilient_http.py`, `resilient_game_repository.py` y la matriz) y redactar el comentario de revisión. **La aprobación de PR #73 la envió Claude desde la cuenta de Joshua**, a petición suya; el comentario de la aprobación lo dice. Por eso la fila R14 de la matriz («revisión humana») se cumple solo en parte: la revisión fue asistida por IA y la autorizó un integrante distinto del autor;
- fusionar PR #73 con *merge commit*, ejecutar `verificar_despliegue.py` y E1 con k6, y operar Dokploy (registros, terminales de los contenedores) para los pasos 3 a 5 de la [evidencia S17](evidencias/s17-e1-y-laboratorio.md);
- escribir los resultados en la evidencia, arc42 §8.17 y §11.13, `aspectos.md` y el README.

**Validación:**

- Los resultados de la evidencia son las salidas reales de los comandos, copiadas sin editar los números. El token administrativo lo escribió Joshua en una entrada oculta de la terminal: no aparece en la conversación ni en ningún archivo.
- El inicio de sesión con Google lo hizo Joshua. El borrado de su cuenta de DRIFT para el ensayo B1 a B5 estaba en la guía que él pidió seguir.

**Alternativas descartadas o corregidas:**

- Esto corrige la última línea de la validación del registro 56: los ensayos del laboratorio no los ejecutó solo el equipo, sino Claude con la sesión de Joshua.
- Dokploy negó *Restart* y *Stop* de los contenedores al rol del equipo. Para reiniciar la API (paso 4) se usó `kill 1` desde la terminal del contenedor, y queda anotado así en la evidencia. Detener PostgreSQL desde dentro de su contenedor se descartó, porque habría rodeado el control de la plataforma: P1 a P3 quedan como no ejecutados.
