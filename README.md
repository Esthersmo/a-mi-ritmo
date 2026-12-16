# A mi ritmo

**A mi ritmo** es una app con pictogramas y actividades sencillas.
Está pensada para personas adultas con diversidad funcional intelectual o mental.
Sigue las pautas de **accesibilidad cognitiva** y **lectura fácil**.

Es un **prototipo**: sirve para probar la app con personas usuarias.

## Qué tiene la app

- **Semáforo** en el inicio: «Estoy bien», «Me cuesta» o «Necesito ayuda».
- **Mi día**: lo que toca ahora y después, paso a paso.
- **Comunicar**: frases con pictogramas que la app puede decir en voz alta.
- **Cuerpo y energía**: cómo me siento.
- **Antes de ir**: prepararse para ir a un sitio nuevo.
- **Practicar**: entrevistas de trabajo, pagar y pasos en sitios.
- **Mi ficha**: lo que otras personas necesitan saber de mí.
- **Zona calma**: ejercicios para tranquilizarse.
- **Dinero claro**: huchas para controlar el gasto de la semana.
- Botón **Necesito ayuda** en todas las pantallas.
- **Zona de la persona acompañante**: se abre manteniendo pulsado.

## Cómo abrir la app

**Opción 1. En internet**
Abre esta dirección en la tablet o el móvil:
https://esthersmo.github.io/a-mi-ritmo/

(Esta dirección funciona cuando GitHub Pages está activado:
Settings → Pages → Branch: `main` → Save.)

**Opción 2. En tu ordenador**
1. Descarga el archivo `index.html`.
2. Ábrelo con el navegador (Chrome, Edge, Safari o Firefox).

La app guarda los datos solo en el propio aparato.
No envía datos a ningún sitio.

## Archivos

- `index.html`: la app completa, en un solo archivo.
- `fuentes/src.html`: el código de la app, sin las imágenes.
- `fuentes/imgs.json`: los pictogramas.
- `fuentes/construir.py`: junta el código y los pictogramas en `index.html`.

Si cambias `fuentes/src.html`, vuelve a crear `index.html` con:

```
python3 fuentes/construir.py
```

## Pictogramas

Los pictogramas son de **ARASAAC** (https://arasaac.org).
Autor de los pictogramas: Sergio Palao.
Origen: ARASAAC.
Propiedad: Gobierno de Aragón (España).

Licencia de los pictogramas: **Creative Commons BY-NC-SA 4.0**
(https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es).

Esto quiere decir:

- Hay que **decir de dónde son** los pictogramas.
- **No** se pueden usar para **ganar dinero**.
- Si se comparten cambiados, hay que usar **la misma licencia**.
