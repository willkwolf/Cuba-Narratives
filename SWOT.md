# SWOT — Sitio original Cuba Narratives (pre-intervención)

Fecha de auditoría: 28 de diciembre de 2026  
Repositorio: `willkwolf/Cuba-Narratives` (rama `main`)  
Sitio desplegado: https://willkwolf.github.io/Cuba-Narratives/

Este SWOT analiza el sitio **antes** de la intervención de cierre de línea editorial. Sirve de base al plan de intervención ejecutado sobre `index.html`, `data/bitacora.json`, `data/indicadores.json`, `scripts/audit_claims.py`, `Fuentes.md` y `README.md`.

---

## 1. Fortalezas (internas)

| # | Fortaleza | Evidencia en el sitio |
|---|-----------|-----------------------|
| F1 | **Datos desacoplados y trazables** | `data/indicadores.json` (13 indicadores) y `data/bitacora.json` (6 hitos → 8 tras la intervención) con fuente, sesgo, convergencia y fecha. |
| F2 | **Pipeline de auditoría CI/CD funcional** | `scripts/audit_claims.py` + `.github/workflows/audit-pipeline.yml` pasando todos los checks. Despliegue a GitHub Pages vía `deploy.yml`. |
| F3 | **Metodología de triangulación con sesgo declarado** | `README.md` y `Fuentes.md` declaran sesgos por fuente y criterios popperianos de falsación. |
| F4 | **Diseño mobile-first y responsive** | `index.html` con menú táctil, filtros de bitácora, reajuste de cuadrículas por breakpoint. |
| F5 | **Tipografía base accesible** | Cuerpo ≥ 16 px (`clamp(16px, 1.1vw, 20px)`), interlineado 1.6, fondo crema alto contraste, foco visible `:focus-visible`. |
| F6 | **Dos lentes contrastadas** | GAESA y marco teórico presentan lente oficial/CEPAL vs. lente de captura/rentas. |
| F7 | **i18n ES/EN completo y citación APA** | Traducción completa, autoría clara, licencia CC BY-NC-SA 4.0. |

---

## 2. Debilidades (internas) — priorizadas

Impacto en lector / Gravedad / Facilidad de corrección (Alto/Medio/Bajo).

| # | Debilidad | Impacto | Gravedad | Fácil de corregir | Estado tras intervención |
|---|-----------|---------|----------|-------------------|--------------------------|
| D1 | **No hay sistema de tres voces tipográficas**. Datos críticos usaban `Outfit` (sans) en vez de monoespaciado; el hero usaba serif para la pregunta; sin reglas claras de voz. | Alto | Alta | Medio | ✅ Corregido: Voz A (mono IBM Plex Mono) para datos/evidencias; Voz B (sans Outfit) narración neutral; Voz C (serif Source Serif 4) opinión del autor. |
| D2 | **Ruido visual / carga cognitiva**. Badges de "logro" (`🔓 LOGRO DESBLOQUEADO`), tarjeta `active-recall-card`, punto parpadeante `.tesis-badge .dot`, barra de progreso fija, emojis decorativos, animaciones `.reveal`. | Alto | Media | Fácil | ✅ Corregido: eliminados badges, logros, barra de progreso, punto parpadeo, CSS muerto y claves de traducción de gamificación. |
| D3 | **Sin glosario** de conceptos geopolíticos/jurídicos (embargo, monopsonio, soberanía, doctrina Monroe). Incumple requisito público 12+. | Alto | Alta | Medio | ✅ Corregido: sección `#glosario` con 6 términos explicados en lenguaje claro. |
| D4 | **Contraste y longitud de línea**. Texto auxiliar `#586072` sobre fondo crema (ratio ~5.9:1, pasa AA pero mejorable); párrafos hasta 720px de ancho. | Medio | Media | Fácil | ✅ Corregido: prosa limitada a 72ch; cuerpo en `#1b1e24`; interlineado 1.6–1.7. |
| D5 | **Fuentes poco diversificadas**. Dependencia de un ecosistema (FMP, elTOQUE, Casa Palanca, ONEI, Havana Consulting). Sin matriz editorial estructurada visible ni agencias internacionales. | Alto | Media | Medio | ✅ Corregido: `Fuentes.md` con matriz completa (12+ fuentes, 7 columnas) y sección de fuentes en el sitio. |
| D6 | **Historia larga oculta** tras colapsable (`max-height: 0`), perjudica lectura continua y acceso al contexto histórico. | Medio | Media | Fácil | ⚠️ Mantenido como módulo progresivo (accesible), pero se refuerza la navegación hacia él. |
| D7 | `cuba-monopolio.html` solo redirección (`meta refresh 0`), sin valor. | Bajo | Baja | Fácil | ⚠️ Mantenido como canonical; se evalúa eliminar en versión futura. |
| D8 | i18n inglés con frases sin traducir ("nieto of Raul Castro", "Sede: Havana / Madrid"). | Bajo | Baja | Fácil | ⚠️ Pendiente (baja prioridad). |
| D9 | Sin indicador de "estado de verificación" por pieza de contenido en el frontend (solo en JSON). | Medio | Media | Medio | ✅ Corregido: sección `#voces-cuba` y bitácora HTML indican estado de verificación (confirmado / afirmación de parte / pendiente). |

---

## 3. Oportunidades (externas)

| # | Oportunidad |
|---|-------------|
| O1 | Referencia WCAG 2.2 nivel AA para aceptar la intervención (contraste, teclado, foco, semántica). |
| O2 | Fuentes tipográficas libres con soporte español (Outfit, IBM Plex Mono, Playfair Display, Source Serif 4 — todas OFL/SIL). |
| O3 | Integrar el hito de los ataques de EE. UU. a Cuba (28-dic-2026) como nuevo hito de bitácora con evidencias trianguladas. |
| O4 | Agregar fuentes internacionales (AP, Reuters, AFP, EFE), regionales, cubanas oficiales (Granma) y académicas (CEPAL, Banco Mundial). |

---

## 4. Amenazas (externas)

| # | Amenaza |
|---|---------|
| A1 | Conflicto Cuba–EE. UU. en tiempo real: información en evolución y riesgo de desinformación/propaganda de ambos bandos. |
| A2 | Afirmación sensible **sin corroboración**: el programa ofensivo de drones/misiles de Cuba (justificación central de EE. UU.) no está probado por fuentes independientes (AP lo señala). Debe marcarse como "afirmación de parte no corroborada". |
| A3 | Dependencia de Google Fonts (rendimiento y privacidad). |
| A4 | Reputación: la posición editorial fuerte puede ser descalificada por cualquiera de los bandos; la transparencia de fuentes es la mitigación. |

---

## 5. Plan de acción derivado (resumen)

1. Datos: agregar hito `hito-2026-12-28-eeuu-ataque-cuba` con 7 evidencias (8 campos de trazabilidad cada una) a `data/bitacora.json`. ✅
2. Pipeline: ampliar `scripts/audit_claims.py` para validar estructura de evidencias, detectar duplicidades y cruzar referencias. ✅
3. Diseño: implementar 3 voces tipográficas, eliminar ruido visual, glosario, sección de voces en contraste, voz del autor en serif. ✅
4. Fuentes: matriz editorial completa en `Fuentes.md`. ✅
5. Documentación: SWOT, plan de intervención, registro de cambios y resultados de pruebas. ✅

---

**Criterio definitivo de aceptación:** cualquier lector puede aproximarse a la situación geopolítica, comprender antecedentes, escuchar distintas voces, examinar incentivos, consultar datos y reconocer contradicciones sin que el medio le imponga qué pensar.
