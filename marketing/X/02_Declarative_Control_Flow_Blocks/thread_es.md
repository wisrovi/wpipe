🧵 1/3 Los flujos reales nunca son solo A -> B -> C.

Meter if/else anidados e hilos manuales dentro de tu lógica de negocio vuelve tus pipelines imposibles de testear.

WPipe v2.2.0 exporta 4 bloques de control componibles en el nivel superior. 👇

---
2/3 Condition, For, Parallel y Background:

from wpipe import Pipeline, Condition, step
@step(name="s")
def s(c): return {"score": 0.9}
@step(name="ok")
def ok(c): return {"ok": True}
Pipeline(pipeline_name="cf").set_steps([s, Condition("score>0.8", [ok])]).run({})

---
3/3 MIT · Python >=3.9 · Usa bucles For acotados y alcance single-node.

¿Cómo mantienes testeables las ramificaciones y jobs en Python?

Prueba en 10s: pip install wpipe
⭐ https://github.com/wisrovi/wpipe

#Python #OpenSource #WisroviSuite
