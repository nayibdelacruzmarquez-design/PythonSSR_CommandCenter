# Proyecto 1 - El Arquitecto de la Experiencia: Centro de Comando Python SSR

Este proyecto implementa la interfaz gráfica de usuario (GUI) responsiva y orientada a eventos para el panel de control estratégico de una infraestructura de misión crítica, desarrollado bajo estrictos estándares de modularidad y usabilidad.

---

## 1. Arquitectura de Software (Estructura Modular)

A diferencia de los scripts monolíticos tradicionales, este sistema aplica el principio de **Responsabilidad Única** dividiendo el software en paquetes especializados:

*   **`main.py`**: Punto de entrada único y limpio que inicializa el bucle principal de eventos (`mainloop`).
*   **`ui/main_window.py`**: Capa de presentación. Contiene la construcción jerárquica de la interfaz empleando 3 `Frames` principales anidados (`Header`, `Main Area` con sub-paneles en `Grid`, y `Footer`).
*   **`core/validator.py`**: Lógica de negocio e intercepciones del sistema, encargado de las validaciones de datos en tiempo real de forma agnóstica a la UI.
*   **`config/styles.py`**: Diccionario centralizado de diseño que almacena las propiedades cromáticas semánticas para los modos Visuales.

---

## 2. Mapa Mental de Eventos (Paso 1.2)

El comportamiento dinámico de la interfaz responde al paradigma orientado a eventos bajo el siguiente flujo lógico:

*   **Evento: Entrada de Texto en ID Operador (`Key`)**
    *   *Detonante:* El usuario presiona una tecla en el campo.
    *   *Acción:* `UIValidator.validate_numeric` intercepta el flujo. Si no es un dígito, rechaza la entrada en tiempo real sin romper la GUI.
*   **Evento: Clic en 'CONECTAR NODO' (`Button-1`)**
    *   *Detonante:* Pulsación del botón de enlace.
    *   *Validación:* Comprobación de campos vacíos. Si falta algún dato, se suspende la acción y emerge un `messagebox.showwarning`.
    *   *Estado de Transición:* Se deshabilita el botón (`disabled`), el canvas del semáforo cambia a color Azul (Carga) y se imprime el handshake en la consola de logs.
    *   *Simulación Asíncrona:* Se invoca `.after(2000)` para delegar la espera al gestor de eventos sin congelar la pantalla.
    *   *Estado Final:* Al expirar el tiempo, el semáforo cambia a Verde (En línea) y se habilita el botón de desconexión.
*   **Evento: Alternar Interfaz (`🌓 MODO`)**
    *   *Detonante:* Clic en el botón del Header.
    *   *Acción:* Modificación del estado global del tema en memoria (`dark` / `light`) y repintado dinámico recursivo de la paleta de colores.

---

## 3. Micro-Reto de Juicio Crítico & Mitigación (Paso 1.3)

Durante la fase de abstracción se identificaron dos puntos críticos de fricción en la experiencia de usuario (UX):

1.  **Saturación del Bucle Principal por Logs Masivos:** La inserción de miles de registros de red en un componente de texto plano puede degradar el rendimiento del renderizado en hardware limitado.
    *   *Mitigación:* Se implementó un componente `Listbox` acoplado de forma nativa a un `Scrollbar` con un método de autoscroll automático (`see(tk.END)`), asegurando un procesamiento lineal eficiente.
2.  **Bloqueo de Interfaz por Latencia de Red:** El uso de suspensiones explícitas de tiempo (`time.sleep()`) detiene por completo el hilo principal de ejecuciones de Tkinter, provocando que la ventana aparezca como "No responde".
    *   *Mitigación:* Se optó por la **Opción B de Maestría Digital**, empleando métodos `.after()` controlados por callbacks internos para simular la asincronía del servidor de forma discreta y fluida.

---

## 4. Requisitos del Sistema y Ejecución

*   **Dependencias:** El desarrollo se construyó utilizando la librería estándar integrada de Python 3.x, por lo que **no requiere** instalaciones externas vía `pip`.
*   **Comando de Arranque:** Ejecutar desde la raíz del proyecto mediante la terminal de PyCharm:
    ```bash
    python main.py
    ```
    
---

## 5. Evidencia de ejecución

La demostración del correcto funcionamiento de la interfaz (validaciones numéricas en tiempo real, control de credenciales incompletas, simulación de conexión de 2 segundos mediante eventos asíncronos y alternancia dinámica de temas visuales) se encuentra disponible en los siguientes formatos:

* **Local:** Archivo multimedia ubicado en el directorio local: `docs/demostración_P1U2.mp4`
