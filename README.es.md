# Travel Journal Studio · Planifica tu viaje con IA y crea un diario interactivo

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Español**

**Travel Journal Studio** es una herramienta de código abierto para Codex y otros asistentes de IA que admiten habilidades locales («skills»). El asistente convierte tus ideas, un itinerario o una guía en PDF en un diario de viaje ilustrado en formato web para ordenador y móvil.

En casa, abre el diario a doble página. Desde el tren, toca el mapa del día para consultar la próxima parada y ver dónde comer por la zona.

[Cómo instalar la habilidad en Codex](#install) · [Cómo probar la demo en local con Python 3](#demo) · [FAQ](#faq)

## Ocho días en Kansai, Japón

![Doble página de Kioto con ruta ilustrada y pestañas por fecha](docs/screenshots/kansai-desktop.webp)

La demo en chino muestra un viaje ficticio del 3 al 10 de enero de 2030. Elige un día para consultar el horario, las sugerencias para comer y la estimación de pasos. Toca un lugar para ver su ficha o cambia al plano de la ciudad.

<img src="docs/screenshots/kansai-mobile.webp" width="320" alt="Vista móvil de Osaka con mapa interactivo y selector de día" />

<a id="install"></a>
## Cómo instalar la habilidad en Codex

Para la primera instalación, ejecuta este comando con Git y reinicia el cliente. Si ya existe la carpeta, revisa los cambios locales antes de actualizar.

```bash
git clone https://github.com/Naissy/travel-journal-studio-public.git ~/.codex/skills/travel-journal-studio
```

### Ejemplo de solicitud a partir de un PDF

> $travel-journal-studio Crea un diario de viaje para dos amigos que visitarán Kioto y Osaka del 5 al 9 de abril de 2027. Nos gustan los jardines y las cafeterías pequeñas. Respeta las reservas del PDF adjunto y avisa si se solapan. Prepara primero un día con un mapa ilustrado y fichas de lugares que se puedan abrir desde el móvil.

<a id="demo"></a>
## Cómo probar la demo en local con Python 3

Ejecuta estos comandos desde la raíz del repositorio clonado para reconstruir el ejemplo. Para crear tu propio itinerario, usa la habilidad en una conversación.

```bash
cd ~/.codex/skills/travel-journal-studio
python3 example/studio/build.py
python3 -m http.server 8000 --directory example/site
```

[http://localhost:8000](http://localhost:8000) · Abre la vista previa local. El mapa base y los tipos de cambio recientes requieren conexión a internet. La guía de bolsillo contiene información de ejemplo.

## ¿Qué puedo personalizar?

- **Ritmo y rutas diarias** — Puedes pedir solo el itinerario o la web completa. Por defecto, la jornada empieza a las 9 y termina en el hotel a las 20, hora local, con la cena y el regreso incluidos. Si cambia una reserva, pide que se actualicen el horario, los marcadores y las fichas afectadas.
- **[Compañeros en pixel art](references/traveler-profiles.md)** — Elige un personaje original, un avatar inspirado en tu aspecto o ninguno. La foto es opcional. Si quieres, responde a ocho preguntas para ver tus preferencias de viaje en un gráfico.
- **[Guía de bolsillo](references/destination-pocket.md)** — Pide información sobre transporte, pagos, costumbres y frases útiles con fuentes y fechas de consulta. Si visitas varios países, hay que investigar y verificar los datos y las monedas de cada destino.

## FAQ

### ¿El mapa ofrece navegación en tiempo real?

La demo usa Leaflet y OpenStreetMap. Las líneas discontinuas indican el orden de las visitas. Para seguir tu posición por GPS o consultar transbordos, usa una aplicación de navegación.

![Mapa con hoteles y puntos de interés](docs/screenshots/gps-map.webp)

### ¿Puedo planificar viajes fuera de Japón?

Sí. Pide fuentes locales y monedas específicas para cada destino. El conversor de yenes japoneses y yuanes chinos muestra un tipo de cambio orientativo con fecha.

<img src="docs/screenshots/pocket-guide.webp" width="650" alt="Guía con buscador y conversor de monedas" />

### ¿Se hacen reservas o se publica la web automáticamente?

Las reservas se gestionan por separado. El asistente prepara archivos editables y comprueba las páginas. La publicación requiere tu aprobación. Retira los datos privados antes de compartir el diario en público.

## Recursos técnicos y licencia

[SKILL.md](SKILL.md) · [Workflow](references/workflow.md) · [Data contract](references/data-contract.md) · [Performance](references/loading-performance.md) · [Maintenance](references/maintenance.md) · [Contributing](CONTRIBUTING.md)

El código y la documentación originales se distribuyen bajo la licencia [MIT](LICENSE). Las ilustraciones y los personajes ficticios de la demo son imágenes generadas. Consulta los avisos de terceros sobre las fuentes y los mapas. [THIRD_PARTY.md](THIRD_PARTY.md)
