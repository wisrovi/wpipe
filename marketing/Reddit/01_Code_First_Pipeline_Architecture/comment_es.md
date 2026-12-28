**[ES — Comentario oficial del autor]**

La mayoría de automatizaciones en Python empiezan como un script de 30 líneas y acaban en código espagueti imposible de depurar.

1. Python puro >=3.9 bajo licencia MIT y sin necesidad de broker externo.
2. Lazy loading mediante _LAZY_MAP para diferir módulos pesados hasta su uso.
3. Flujo predecible de contexto entre cada @step decorado.

Limitación conocida: Diseñado para orquestación embebida/single-node, no para scheduling multi-clúster en Kubernetes.

Repositorio: https://github.com/wisrovi/wpipe
