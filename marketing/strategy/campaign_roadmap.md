# Hoja de Ruta de Campaña y Funnel — `wpipe`

## 1. Calendario de 12 Días (EN `09:30 CET` / ES `16:30 CET`)
| Día | Slug | Pilar | Etapa Funnel | Persona |
| :-: | :--- | :--- | :--- | :--- |
| 01 | `01_Code_First_Pipeline_Architecture` | Orquestación Code-First | Awareness | Persona C |
| 02 | `02_Declarative_Control_Flow_Blocks` | Orquestación Code-First | Interest | Persona C |
| 03 | `03_SQLite_WAL_Thread_Safe_Pooling` | Resiliencia SQLite WAL | Consideration | Persona A |
| 04 | `04_Smart_Checkpointing_Crash_Recovery` | Resiliencia SQLite WAL | Consideration | Persona B |
| 05 | `05_Parallel_Execution_3_9x_Speedup` | Paralelismo y Recursos | Consideration | Persona B |
| 06 | `06_Timeouts_And_Resource_Monitoring` | Paralelismo y Recursos | Evaluation | Persona A |
| 07 | `07_Pydantic_PipelineContext_Contracts` | Contratos y Async | Interest | Persona C |
| 08 | `08_Async_Pipeline_FastAPI_Parity` | Contratos y Async | Conversion | Persona C |
| 09 | `09_Forensic_Error_Tracebacks_And_Retries` | Observabilidad Forense | Consideration | Persona A |
| 10 | `10_Realtime_Dashboard_And_Exporter` | Observabilidad Forense | Conversion | Persona A |
| 11 | `11_Nested_Composition_And_Tradeoffs` | Operación y Ecosistema | Evaluation | Persona B |
| 12 | `12_Production_YAML_Events_And_Quickstart` | Operación y Ecosistema | Retention/Advocacy | Persona C |

## 2. Regla de Cooldown y Cola
- **Dev.to:** 24 borradores (`published: false`), activación diaria a las `01:00 AM CET` (`0 1 * * *`).
- **LinkedIn:** Cola rodante máxima de 25 posts (`09:30 CET` EN / `16:30 CET` ES), cooldown `600s`–`1200s`.
- **Reddit:** Máximo **1 post principal cada 24h** en `u/wisrovirodriguez` (`EN` principal + `ES` primer comentario).
