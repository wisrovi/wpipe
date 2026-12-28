---
name: wos-marketing-linkedin
description: Estándar profesional para publicaciones técnicas en LinkedIn y generación de carruseles PDF A6 (companion_en.pdf / companion_es.pdf) de 7 páginas con Chrome Headless.
---

# Skill: LinkedIn Technical Posts & A6 Companion Carousels

Define la creación, diseño visual de PDFs adjuntos y programación profesional de publicaciones técnicas en **LinkedIn**.

---

## 1. Horarios, Fechas y Gestión de Cola
- **Frecuencia:** Diaria según rotación semanal (`09:30 AM CET` en **EN** / `16:30 PM CET` en **ES**).
- **Ventana de Programación (Rolling Queue):** Mantener entre **20 y 25 publicaciones programadas** en el compositor nativo de LinkedIn (cubre las próximas 2 semanas sin saturar el límite de cola).
- **Cooldown:** Esperar estrictamente **600 segundos (±15s jitter)** entre cada programación de post.

---

## 2. Anatomía Profesional del Copy (`<NN>_LI_<REPO>_<Slug>_<lang>.md`)
Cada publicación debe mantener un tono de ingeniería senior (directo, sin clichés de IA, centrado en arquitectura y métricas reales):

1. **Título / Hook (`title.txt` / `title_es.txt`):** Pregunta técnica provocadora o afirmación de alto impacto basada en un problema real de producción.
2. **Contexto del Problema (1-2 párrafos cortos):** Contraste claro entre el enfoque tradicional frágil/pesado y la solución propuesta.
3. **3 Bullets de Valor Técnico:** Capacidades concretas verificadas (con métricas reales si existen, ej. `+5.000 ops/seg`, `zero-copy`, `WAL`).
4. **Snippet de Código Real (10–18 líneas):** Código limpio, ejecutable y fiel a la API pública del proyecto.
5. **Llamada a la Acción del Carrusel:** Invitación explícita a revisar la guía adjunta de 7 diapositivas (`companion_en.pdf` / `companion_es.pdf`).
6. **Enlaces Canónicos:** Repositorio GitHub oficial + enlace a PyPI / documentación.
7. **Hashtags (máx. 6-7):** Combinación precisa de tecnología y ecosistema (ej. `#Python #SystemsEngineering #OpenSource #SoftwareArchitecture #DevOps #WisroviSuite`).

---

## 3. Estándar del Carrusel PDF Adjunto (`companion_<lang>.pdf`)
LinkedIn premia el formato documento/carrusel por su retención visual:
- **Formato de Página:** **A6 vertical** (`@page { size: 105mm 148mm; margin: 0; }`).
- **Extensión Exacta:** **7 diapositivas** por idioma (`companion_en.pdf` y `companion_es.pdf`):
  1. **Slide 1 — Portada:** Badge de serie/día, título de alto contraste, subtítulo técnico y autoría (`Wisrovi`).
  2. **Slide 2 — El Problema / Cuello de Botella:** Qué falla en producción sin esta arquitectura.
  3. **Slide 3 — Arquitectura & Flujo:** Diagrama limpio (SVG/HTML de alto contraste) explicando el mecanismo interno.
  4. **Slide 4 — Implementación Real:** Código comentado con resaltado sintáctico legible en móvil.
  5. **Slide 5 — Benchmarks / Garantías:** Métricas reproducibles, complejidad o análisis de fallos.
  6. **Slide 6 — Buenas Prácticas vs Antipatrones:** Checklist accionable de producción.
  7. **Slide 7 — CTA & Ecosistema:** Instalación (`pip install` / CLI), QR o URL de GitHub y referencia a la Suite Wisrovi.
- **Compilación Limpia:** Generar HTML temporal en `tempfile.mkdtemp()`, renderizar con Google Chrome Headless (`--headless --disable-gpu --no-sandbox --print-to-pdf=<dest>`) y eliminar el directorio temporal al finalizar.
