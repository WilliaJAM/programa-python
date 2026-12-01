# Fase 5 - Evaluación Final POA

En esta actividad su objetivo es crear una solución básica a un problema seleccionado, a continuación presento mi elección:

| **Nombre del estudiante**        | **Problema Seleccionado** |
| -------------------------------- | ------------------------- |
| William Johan Artunduaga Marinez | Problema 1                |

Este problema 1 consta de:

## Problema 1

Una matriz almacena datos correspondientes a sesiones de clientes en
una plataforma digital, con el siguiente formato por fila:

**[ID del Cliente, Duración de la sesión (en segundos), Número de clics]**

Se requiere desarrollar una herramienta que permita evaluar el nivel de
compromiso de cada sesión.

### Requisitos de desarrollo

- Datos
  Crear una matriz con al menos 5 sesiones.
- Módulos:
  iniciales:
  Implementar una función que calcule la clasificación de
  compromiso de una sesión a partir de su duración y número de
  clics.
  - **Lógica de negocio:**
    - Clasificar como **“Alto”** si:
      - **Duración > 180** segundos y **Clics > 8**.
    - Clasificar como **“Bajo”** si:
      - **Duración < 60** segundos o **Clics < 3**.
    - Clasificar como **“Medio”** en cualquier otro caso.
    - Salida:
      Mostrar un informe que liste el ID del cliente y su clasificación
      final de compromiso.

>Realizado por: William Johan Artunduaga Marinez
