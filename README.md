# Cuba Narrativas

Evidencia, voces en contraste y datos para comprender la crisis de Cuba sin una lectura impuesta.

Publicación documental, pedagógica y periodística sobre la situación geopolítica de Cuba.

Sitio web en producción: [https://willkwolf.github.io/Cuba-Narratives/](https://willkwolf.github.io/Cuba-Narratives/)

---

## 1. Misión y Alcance

Este proyecto es un laboratorio abierto de periodismo computacional y análisis institucional. Su objetivo es reducir el ruido informativo y desarmar la polarización ideológica que suele dominar el debate sobre Cuba, sometiendo cada narrativa a estándares de verificación cruzada, balances documentales primarios y condiciones formales de falsación.

Para lograrlo, la investigación aborda tres interrogantes estructurales:
1. Incentivos: ¿Quién se beneficia políticamente de que una narrativa específica sea aceptada como la oficial?
2. Contraste empírico: ¿Qué revelan los datos de actores con intereses opuestos cuando se confrontan de manera directa?
3. Falsación científica: ¿Qué condiciones materiales concretas refutarían cada hipótesis formulada?

---

## 2. Metodología de Investigación y Fact-Checking

Esta sección detalla el marco metodológico para auditores académicos, periodistas de investigación y agencias de verificación de datos (fact-checkers como AFP, EFE o unidades independientes).

### A. Triangulación de Fuentes con Sesgo Declarado
El proyecto parte de una premisa epistemológica: en contextos de censura y polarización geopolítica no existen fuentes neutras. La neutralidad simulada suele ser más opaca que el sesgo declarado. Por ende, no se descartan fuentes por su alineación política; se clasifican según sus incentivos y se busca la convergencia empírica:

* Señal confiable: Convergencia en el dato entre fuentes con intereses o incentivos ideológicos opuestos.
* Ruido o propaganda: Coincidencia entre fuentes con el mismo incentivo que no aportan contraste documental independiente.

Espectro de fuentes auditadas:
* Fuentes oficiales del Estado cubano (ONEI, MINREX, discursos de la Asamblea Nacional): Monitoreo de balances de comercio exterior, asignación sectorial de inversiones y turismo. Su sesgo es oficialista, pero sus propios anuarios estadísticos permiten evidenciar contradicciones internas (como la inversión récord en hoteles con ocupación del 25% frente a la caída agrícola).
* Fuentes del exilio técnico y centros de pensamiento (Havana Consulting Group, Cuba Siglo 21): Estimaciones sobre flujos de remesas y control militar. Se someten a contraste crítico para evitar la sobrestimación retórica (por ejemplo, corrigiendo el mito de que GAESA controla más del 70% del PIB a su cifra auditada real del ~40%).
* Fuentes técnicas independientes y periodismo econométrico (elTOQUE, análisis de balances filtrados por Pavel Vidal, Pedro Monreal, Carmelo Mesa-Lago): Auditorías basadas en libros contables directos, tasas representativas del mercado informal y modelos econométricos independientes.
* Organizaciones de derechos humanos e investigaciones de campo (Food Monitor Program, Casa Palanca en alianza con Cubadata): Encuestas presenciales y probabilísticas a miles de hogares cubanos en toda la isla (seguridad alimentaria, colapso de la gratuidad médica y corrupción hospitalaria).
* Organismos internacionales (Relatorías de Naciones Unidas, agencias multilaterales): Evaluaciones formales sobre el impacto del embargo estadounidense (Alena Douhan) contrastadas con denuncias de inseguridad alimentaria y privación material (Relatoría del Derecho a la Alimentación).

### B. Arquitectura de Datos Desacoplada
Para evitar la manipulación de cifras en la interfaz y garantizar la reproducibilidad de los datos:
* Capa de datos estructurada: Los indicadores cuantitativos se almacenan de forma independiente en `data/indicadores.json`. Cada registro incluye su identificador, valor nominal, valor numérico, unidad, fuente primaria, referencia metodológica, fecha y grado de convergencia.
* Bitácora cronológica: Los hitos de la realidad se registran en `data/bitacora.json`, documentando fecha, categoría, fuentes primarias, contraste y su impacto directo sobre las hipótesis de la investigación.
* Capa de presentación: La interfaz web en `index.html` consume y refleja estos datos sin introducir métricas aisladas o desvinculadas de la base de verificación.

### C. Pipeline Automatizado de Auditoría Continua (CI/CD)
El repositorio incorpora un script de auditoría (`scripts/audit_claims.py`) integrado a los flujos de trabajo de GitHub Actions (`.github/workflows/audit-pipeline.yml`):
* Valida la sintaxis y los esquemas JSON de los datasets.
* Comprueba que cada afirmación numérica y cada hito contenga los metadatos de trazabilidad obligatorios.
* Audita la integridad textual y cruzada en el frontend para evitar discrepancias entre los datos certificados y la narrativa pública.

### D. Criterios Popperianos de Falsación (Falsifiability)
Toda hipótesis dentro del proyecto debe ser refutable. No se formulan dogmas cerrados:
* Hipótesis del Monopolio Militar y Captura de Rentas: Si se desmantelara el holding corporativo GAESA (desregulando el comercio exterior de insumos, permitiendo una banca comercial autónoma y liberando el tipo de cambio) y, aun así, la crisis de abasto y la escasez persistieran bajo libre iniciativa ciudadana, la hipótesis de la captura monopólica quedaría falsada.
* Hipótesis del Bloqueo Externo como Causa Exclusiva: Si el embargo y las sanciones de Estados Unidos fueran levantados en su totalidad y, sin embargo, la cúpula estatal mantuviera la asimetría interna de inversión (priorización de resorts vacíos frente a salud y agricultura, y prohibición del comercio exterior autónomo a campesinos), la tesis del bloqueo externo como causa única quedaría falsada.

---

## 3. Bitácora de Evidencia: Trazabilidad contra el Ruido Informativo

El proyecto no oculta los eventos que matizan sus premisas iniciales; los incorpora como hitos fechados en su bitácora viva:

1. Septiembre 2026: Sanciones del Departamento de Estado de EE. UU. (Marco Rubio / OFAC) contra el Banco Exterior de Cuba y la cúpula militar bajo la Orden Ejecutiva 14404. Intensifica el cerco financiero externo, aunque el régimen la utiliza para ocultar su desinversión interna.
2. Mayo 2026: Informe del Food Monitor Program ante la Relatoría Especial de la ONU sobre Alimentación (encuesta nacional de 2,703 hogares): 96% de pérdida de capacidad de compra y privación calórica severa.
3. Noviembre 2025: Filtración de balances internos de GAESA y auditoría de Pavel Vidal (elTOQUE / Columbia): Se corrige el peso de GAESA del mito del >70% al ~40% del PIB, verificando activos por $17,894M USD y depósitos bancarios retenidos por $14,467M USD.
4. Diciembre 2025: Interrupción de suministros petroleros de Venezuela y colapso del Sistema Electroenergético Nacional (SEN). Evidencia que factores físicos externos interactúan con la desinversión secular interna.
5. Febrero 2025: Cuba Siglo 21 y elTOQUE reportan que el 92.68% de las remesas ingresan por canales informales ante las tasas cambiarias oficiales distorsionadas.
6. 2024–2026: Anuarios de la ONEI analizados por Pedro Monreal demuestran que los hoteles de GAESA operan al 25%–30% de ocupación pese a recibir hasta 14 veces más inversión que la agricultura nacional.
7. 2025–2026: Investigación de Casa Palanca y Cubadata (La privatización silenciosa): Encuesta a 2,141 personas en toda la isla revela que el 74.3% paga por atención médica o fármacos formalmente gratuitos, el 78% recurre a influencias personales (palancas) y el 52.2% desiste de tratarse por falta de recursos económicos.

---

## 4. Datos Cuantitativos y Métricas Clave

| Indicador | Magnitud | Fuente Primaria y Metodología | Nivel de Convergencia |
|---|---|---|---|
| Pérdida de capacidad de compra de alimentos esenciales | 96% | Food Monitor Program (Encuesta a 2,703 hogares) | Alta |
| Desplome de producción agrícola nacional (último lustro) | 67% | FMP / Infobae (Mayo 2026) | Media-Alta (convergencia con acopio ONEI) |
| Dependencia de alimentos importados sobre el consumo nacional | 80% | FMP / Martí Noticias / ONEI 2026 | Máxima (reconocido oficialmente) |
| Peso macroeconómico real de GAESA (balances auditados vs. exilio) | 40% vs. >70% | Balances filtrados GAESA (Pavel Vidal / elTOQUE) vs. Havana Consulting | Señal crítica contrastada |
| Reservas líquidas y depósitos en el Banco Financiero Internacional | $14,467M USD | Balances internos de GAESA (Marzo 2024) / elTOQUE | Alta (evidencia contable primaria) |
| Ingresos de GAESA frente al presupuesto tributario del Estado | 3.2x | Balances contables de GAESA / elTOQUE (Noviembre 2025) | Alta |
| Tasa promedio de ocupación hotelera en instalaciones de GAESA | 25% – 30% | ONEI / Análisis de Pedro Monreal (2024-2026) | Máxima (estadística oficial comprobada) |
| Remesas familiares desviadas al mercado cambiario informal | 92.68% | Cuba Siglo 21 / elTOQUE (Febrero 2025) | Máxima (brecha cambiaria abierta) |
| Población que paga por salud o fármacos formalmente gratuitos | 74.3% | Casa Palanca / Cubadata (Encuesta a 2,141 ciudadanos) | Alta (metodología probabilística) |
| Ciudadanos que desisten de recibir atención médica por falta de recursos | 52.2% | Casa Palanca / Cubadata (2025-2026) | Alta (ruptura de universalidad) |
| Hogares donde al menos un miembro se acuesta con hambre | 33.9% | Food Monitor Program (2024-2026) | Alta |
| Caída del volumen total de remesas en 2024 (-70% frente a 2019) | 43% | Cuba Siglo 21 (Febrero 2025) | Alta |

---

## 5. Estructura del Repositorio

```
Cuba-Narratives/
|
|-- README.md                    Documentacion metodologica, fuentes y guia de auditoria
|-- Fuentes.md                   Matriz exhaustiva de sesgos declarados y marco epistemologico
|-- LECCIONES.md                 Directrices de UX, accesibilidad (a11y) y carga cognitiva
|
|-- SWOT.md                    Análisis FODA del sitio original y plan de intervención (ver §7 de este README para cambios implementados)
|-- index.html                 Publicación interactiva bilingüe (ES/EN) con tres voces tipográficas
|-- cuba-monopolio.html        Archivo histórico y redirección a index.html
|
|-- data/
|   |-- indicadores.json         Metricas cuantitativas estructuradas y trazables
|   `-- bitacora.json            Registro cronologico de hitos y ajustes de hipotesis
|
|-- scripts/
|   `-- audit_claims.py          Auditor automatico de consistencia de datos y textos
|
`-- .github/workflows/
    |-- deploy.yml               Despliegue continuo en GitHub Pages
    `-- audit-pipeline.yml       Pipeline de verificacion y prueba de esquemas JSON
```

---

## 6. Estado del Proyecto y Hoja de Ruta

El proyecto opera como un sistema continuo y modular:

* Estado actual: Intervención de cierre de línea editorial ejecutada y verificada (diciembre 2026). Datos desacoplados en `data/`, bitácora ampliada a 8 hitos (incluye el ataque de EE. UU. a Cuba del 28-dic-2026 con 7 evidencias trianguladas), sistema tipográfico de tres voces, glosario, sección de voces en contraste, matriz de fuentes diversificada en `Fuentes.md`, pipeline de auditoría ampliado y pasando, y despliegue en GitHub Pages operativo.
* Siguiente fase: Automatización de alertas para nuevas filtraciones contables y reportes de organismos internacionales, y estandarización del pipeline para investigaciones comparadas multicaso en la región.

---

## 7. Plan de Intervención y Cambios Implementados (diciembre 2026)

### 7.1. Actualización de noticias y evidencia (Fase 1 — prioridad absoluta)
Se investigó y documentó el hito **ataques militares de Estados Unidos contra objetivos en Cuba (28 de diciembre de 2026)** y las narrativas de los gobiernos involucrados. Se agregó el hito `hito-2026-12-28-eeuu-ataque-cuba` a `data/bitacora.json` con 7 evidencias, cada una con los 8 campos de trazabilidad exigidos (identificador/referencia, fuente original, fechas, declaración, perspectiva e intereses, evidencias independientes, estado de verificación, observaciones) plus historial de actualización.

**Estado de verificación del hito:** el ataque, la fecha, los objetivos generales y una persona herida están **confirmados** por EFE, AP y Al Jazeera. La justificación central de EE. UU. (programa ofensivo de drones y misiles de Cuba) es una **afirmación de parte no corroborada** (AP advierte que no está claro si existe). La negación de Cuba es una **versión de parte**. Se distingue claramente entre hecho comprobado, afirmación de parte y pendiente de corroboración.

### 7.2. Auditoría SWOT y plan de intervención
Se elaboró el SWOT del sitio original (`SWOT.md`) centrado en accesibilidad, experiencia móvil, jerarquía visual, navegación, identificación de fuentes, capacidad de consulta de datos, voces editoriales y rendimiento. Se priorizaron hallazgos y se convirtieron en el plan de intervención ejecutado (ver `SWOT.md` §5).

### 7.3. Accesibilidad y experiencia de lectura (WCAG 2.2 AA)
* Texto principal ≥ 16 px (`clamp(16px, …)`), interlineado 1.6, prosa limitada a 72 caracteres de línea (`max-width: 72ch`) para evitar fatiga visual.
* Separación suficiente entre párrafos y secciones; contraste de texto principal sobre fondo crema (>10:1).
* Navegación por teclado, foco visible (`:focus-visible`), estructura semántica (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`) y encabezados jerárquicos sin saltos.
* No se transmite información solo por color; las tarjetas de fuentes y voces incluyen etiquetas de estado además del color.
* Enlaces descriptivos, `lang` correcto, y experiencia verificada en pantallas móviles pequeñas (menús táctiles, modales, contadores, filtros de bitácora).

### 7.4. Sistema tipográfico: tres voces editoriales
* **Voz A — Reportes duros y datos críticos:** monoespaciada `IBM Plex Mono` (estadísticas, cifras económicas, cronologías, extractos documentales, evidencias).
* **Voz B — Narración neutral:** sans-serif `Outfit` (tipografía principal; explicación periodística, antecedentes, contexto histórico).
* **Voz C — Voz literaria y opinión del autor:** serif `Source Serif 4` (reflexiones e interpretaciones propias, claramente identificadas como opinión, nunca como hecho verificado).
Todas las fuentes son libres (OFL/SIL), con soporte para caracteres del español. Se añadió `Source Serif 4` a la carga tipográfica y se definieron las clases `.dato-value` (mono) y `.voz-autor` (serif literario).

### 7.5. Diversidad y calidad de las fuentes (Fase 6)
Se amplió y diversificó la base de fuentes: agencias internacionales (AP, Reuters, AFP, EFE), medios independientes y regionales, publicaciones latinoamericanas y caribeñas, medios cubanos oficiales e independientes (Granma, 14ymedio, Diario de Cuba), instituciones internacionales (ONU, CEPAL, Banco Mundial), centros de investigación y fuentes primarias/estadísticas oficiales (ONEI, Departamento de Estado/OFAC, balances filtrados de GAESA). Matriz completa con 7 columnas en `Fuentes.md` §5. No se asume fuente neutral; se declara el sesgo de cada una y se exige convergencia entre opuestos.

### 7.6. Arquitectura narrativa pedagógica
Estructura progresiva implementada: contexto histórico → actores e intereses → acontecimientos → narrativas enfrentadas → datos y evidencias → contradicciones → consecuencias → preguntas abiertas. Nueva sección `#voces-cuba` que superpone la voz de EE. UU. (Trump/Rubio/Hegseth), la de Cuba (Díaz-Canel/Soberón) y las independientes/internacionales (AP/AFP/EFE/ONU), cada una con su estado de verificación. Nueva sección `#voz-autor` (serif literario) con la opinión del autor claramente identificada. Nueva sección `#glosario` con 6 conceptos explicados para lectores desde los 12 años (embargo, monopsonio, soberanía, doctrina Monroe, GAESA, afirmación de parte vs. hecho confirmado).

### 7.7. Limpieza visual (Fase 9)
Eliminados: badges de "logro" (`🔓 LOGRO DESBLOQUEADO`), tarjetas de autoevaluación (`active-recall-card`), punto parpadeante (`.tesis-badge .dot`), barra de progreso fija, CSS muerto de gamificación y claves de traducción de logros/recall. Se conservaron todos los elementos funcionales necesarios para identificar fuentes, fechas, autores, referencias, estados de verificación y advertencias metodológicas.

### 7.8. Ingeniería y corrección del pipeline (Fase 8)
Se amplió `scripts/audit_claims.py` para: validar la estructura de evidencias (8 campos de trazabilidad) en la bitácora, detectar identificadores de hito duplicados y cruzar referencias fuente↔contenido. El pipeline se ejecutó tras cada cambio y pasa todos los checks (JSONs válidos, 8 hitos, 13 indicadores, 7 evidencias del nuevo hito, sin duplicidades, integración HTML verificada). No se ocultaron errores mediante excepciones ni omisiones de pruebas.

---

## 8. Declaración de Independencia y Licencia

Este repositorio produce investigación periodística, económica e intelectual. No representa a ningún partido, gobierno o grupo de interés. Todas las fuentes se identifican de forma abierta para que auditores externos puedan replicar, refutar o matizar las conclusiones.

Licencia: Creative Commons Atribución-NoComercial-CompartirIgual 4.0 Internacional (CC BY-NC-SA 4.0).
