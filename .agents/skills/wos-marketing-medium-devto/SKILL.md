---
name: wos-marketing-medium-devto
description: Estándar editorial para artículos técnicos largos en Medium y Dev.to (frontmatter YAML, borradores Draft, activación por cron a la 1:00 AM CET y tono arquitectónico).
---

# Skill: Medium & Dev.to Technical Deep-Dives

Define la redacción, estructura y flujo de publicación automatizado para artículos técnicos en **Medium** y **Dev.to**.

---

## 1. Estándar para Medium (`Medium/<NN>_<Slug>/`)
Medium está orientado a lectura profunda y arquitectura de software:
- **Archivos:** `<NN>_MED_<REPO>_<Slug>_en.md` y `<NN>_MED_<REPO>_<Slug>_es.md`.
- **Estructura Editorial Obligatoria:**
  1. **H1 Título Principal** + **H2 Subtítulo (`Architectural Deep Dive:` / `Inmersión Arquitectónica:`)**.
  2. **Hook Inicial:** Pregunta técnica o tesis de diseño sin relleno introductorio.
  3. **Sección 1 — El Dilema Técnico:** Análisis honesto de los trade-offs entre soluciones existentes (ej. simplicidad sin tipos vs. frameworks pesados).
  4. **Sección 2 — Plano Técnico de Implementación:** Explicación del diseño interno acompañada de un snippet de código real y completo.
  5. **Sección 3 — Logros Clave de Ingeniería (3 puntos numerados):** Beneficios verificables (rendimiento, concurrencia, seguridad, cero boilerplate).
  6. **Pie Canónico:** Separador `---` seguido de invitación en cursiva al repositorio GitHub y comando de instalación (`pip install ...`).
- **Buenas Prácticas Medium:** Configurar `Canonical URL` apuntando al repositorio o portal oficial (`https://wisrovi.dev`) cuando aplique para preservar autoridad SEO.

---

## 2. Estándar para Dev.to (`Dev.to/<NN>_<Slug>/`)
Dev.to prioriza contenido práctico, directo y amigable para desarrolladores:
- **Archivos:** `<NN>_DEV_<REPO>_<Slug>_en.md` y `<NN>_DEV_<REPO>_<Slug>_es.md`.
- **Frontmatter YAML Obligatorio:**
  ```yaml
  ---
  title: <Título exacto en EN o ES>
  published: false   # Siempre false al cargar borradores futuros; true al activar en su día
  tags: python, architecture, opensource, spanish   # Máximo 4 tags en minúsculas sin #
  ---
  ```
  - *Nota de idioma:* Incluir el tag `spanish` en las versiones `ES` para segmentación correcta en Dev.to.
- **Estructura del Cuerpo:**
  1. **H1 Título** + **Hook de 2 líneas**.
  2. **Bloque de Implementación Real:** Código Python/Rust/Shell listo para copiar y ejecutar.
  3. **Lista de Diferenciadores ("Why X matters" / "Por qué X marca la diferencia"):** 4 bullets concisos y técnicos.
  4. **CTA Final:** Enlace directo a GitHub.

---

## 3. Protocolo de Carga, Fechas y Activación
1. **Carga Anticipada como Borrador (`DRAFT_SAVED`):** Subir los artículos futuros con `published: false`, aplicando un cooldown estricto de **600 segundos** entre peticiones.
2. **Activación Diaria (`01:00 AM CET`):** El cron diario cambia `published: false` → `published: true` únicamente para los artículos del `Dia_Campana` correspondiente, captura la URL permanente y actualiza `marketing_master_tracking.csv` a `PUBLISHED`.
3. **Horarios de Referencia:** Bloque `EN` (`09:30 AM CET`) y bloque `ES` (`16:30 PM CET`).
