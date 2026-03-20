# Sistema de Registro de Visitantes (CRUD con Tkinter)

##  Descripción

Este proyecto consiste en una aplicación de escritorio desarrollada en Python utilizando **Tkinter**, que permite gestionar el registro de visitantes en una oficina mediante operaciones CRUD básicas.

El sistema está diseñado bajo una **arquitectura modular por capas**, separando claramente la lógica de negocio, la interfaz gráfica y el modelo de datos, siguiendo buenas prácticas de desarrollo de software.

---

##  Objetivo

Implementar una aplicación que permita:

* Registrar nuevos visitantes
* Visualizar los registros en una tabla dinámica
* Eliminar visitantes seleccionados
* Limpiar los campos del formulario

-

### 🔹 Descripción de capas

* **Modelo (`modelos`)**
  Define la estructura del objeto Visitante.

* **Servicios (`servicios`)**
  Contiene la lógica de negocio y operaciones CRUD.

* **UI (`ui`)**
  Maneja la interacción con el usuario mediante Tkinter.

* **Main (`main.py`)**
  Inicializa la aplicación y realiza la inyección de dependencias.

---

##  Conceptos Aplicados

* Programación Orientada a Objetos (POO)
* Encapsulamiento (atributos privados y propiedades)
* Inyección de Dependencias
* Separación de responsabilidades (arquitectura por capas)
* Manejo de errores con excepciones
* Validaciones de entrada

---

## Interfaz de Usuario

La aplicación incluye:

* Formulario para ingreso de datos:

  * Cédula
  * Nombre
  * Motivo

* Botones de acción:

  * Registrar
  * Eliminar
  * Limpiar

* Tabla dinámica (`Treeview`) para visualizar los visitantes

* Mensajes emergentes (`messagebox`) para:

  * Confirmaciones
  * Errores
  * Validaciones

---

##  Requisitos

* Python 3.x
* Tkinter (incluido por defecto en Python)

---

##  Ejecución del Proyecto

1. Clonar o descargar el proyecto
2. Abrir una terminal en la carpeta `visitas_app`
3. Ejecutar:

```bash
python main.py
```

---

## 🚨 Validaciones Implementadas

* No se permiten campos vacíos
* No se permiten cédulas duplicadas
* Se debe seleccionar un registro para eliminar



## 📌 Consideraciones Técnicas

* La lista de visitantes se mantiene en memoria (no persistente)
* El sistema está preparado para escalar (ej: agregar base de datos)
* La UI no contiene lógica de negocio (principio de desacoplamiento)


## 👨‍💻 Autor

Reyes Vasquez Rosa Magdalena


Uso educativo.
