---
name: wos-marketing-community-social
description: Estándar de publicación profesional y reglas anti-spam para Reddit (u/wisrovirodriguez), X (hilos técnicos) e Indie Hackers (builders).
---

# Skill: Reddit, X (Twitter) & Indie Hackers

Define el tono nativo de cada comunidad, el formato técnico exacto y las restricciones anti-spam para evitar bloqueos o shadowbans.

---

## 1. Reddit (`Reddit/<NN>_<Slug>/`)
Reddit penaliza la autopromoción agresiva y las ráfagas automatizadas. Se aplica tolerancia cero al spam:
- **Cuenta Oficial:** `u/wisrovirodriguez`.
- **Regla Estricta de Frecuencia:** **Máximo 1 post principal cada 24 horas** (rotando el repositorio del día según el calendario maestro).
- **Cooldown:** Mínimo **600 segundos (10 min)** antes y después de cualquier interacción en Reddit.
- **Formato del Post Principal (`EN` a las `09:30 AM CET`):**
  - **Título:** Prefijo `[P]` (Project) o `[Showcase]` + título técnico claro sin clickbait.
  - **Cuerpo:** Contexto del vacío técnico que resuelve, 3 puntos numerados de arquitectura, snippet de código real, y cierre invitando a feedback técnico ("Feedback and contributions welcome" + GitHub + `pip install`).
- **Estrategia Bilingüe (`ES` a las `16:30 PM CET`):**
  - En lugar de duplicar hilos, publicar la versión en español como **primer comentario fijado/oficial del autor** dentro del mismo hilo.

---

## 2. X / Twitter (`X/<NN>_<Slug>/`)
Formato de **micro-hilo técnico de 3 tuits** (`09:30 AM CET` EN / `16:30 PM CET` ES):
- **Tuit 1/3 (Hook + Problema):** `🧵 1/3 <Título>` + 1–2 frases con la propuesta de valor central.
- **Tuit 2/3 (Código / Evidencia):** `2/3` + breve explicación + bloque de código conciso (o imagen/captura de alta resolución del snippet si excede el límite de caracteres).
- **Tuit 3/3 (CTA + Hashtags):** `3/3` Licencia (`MIT`), parte de `wOS / Suite Wisrovi`, enlace a GitHub (`⭐`), comando de instalación (`📦`), y máximo **5 hashtags** técnicos relevantes (`#Python #OpenSource #DevOps ...`).

---

## 3. Indie Hackers (`Indie_Hackers/<NN>_<Slug>/`)
Comunidad orientada a fundadores, *solo-builders* y eficiencia en costes/tiempo:
- **Tono:** Cercano, pragmático y transparente ("¡Hola builders! 👋" / "Hey builders! 👋").
- **Estructura:**
  1. **Hook de Producto / Coste:** Explicar qué fricción operativa o coste de infraestructura elimina (ej. evitar clústeres gestionados innecesarios o boilerplate repetitivo).
  2. **Solución + Código Real:** Mostrar en pocas líneas lo rápido que se integra en un MVP o microservicio.
  3. **Pregunta Abierta a la Comunidad:** Cerrar siempre con una pregunta real para fomentar debate técnico (ej. *"¿Cómo gestionáis el almacenamiento en vuestros microservicios?"*) + enlace a GitHub.
