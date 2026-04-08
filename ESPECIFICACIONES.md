# Especificaciones - Enciclopedia Wiki (CS50)

## Requisitos principales

### 1. Página de entrada

**Ruta:** `/wiki/TITLE` (donde TITLE es el título de una entrada)

**Funcionalidad:**
- Mostrar el contenido de la entrada de enciclopedia
- Obtener el contenido llamando a la función apropiada en `util`
- Si la entrada **no existe**: mostrar página de error indicando que la página no fue encontrada
- Si la entrada **existe**: mostrar página con el contenido y usar el nombre de la entrada como título

### 2. Página de índice

**Cambios en `index.html`:**
- ~~Simplemente enumerar~~ los nombres de las páginas
- ✅ Hacer que los nombres sean **clickeables**
- Los usuarios pueden hacer clic en cualquier nombre para ir directamente a esa página

### 3. Búsqueda

**Cuadro de búsqueda en la barra lateral:**

- Si la query **coincide exactamente** con una entrada:
  - Redirigir directamente a esa página
  
- Si la query **no coincide exactamente**:
  - Llevar a página de resultados de búsqueda
  - Mostrar todas las entradas que contengan la query como subcadena
  - *Ejemplo:* buscar "ytho" debe mostrar "Python"
  
- Los resultados deben ser clickeables para ir a cada entrada

### 4. Nueva página

**Ruta:** Botón "Crear nueva página" en la barra lateral

**Funcionalidad:**
- Formulario con:
  - Campo para el **título** de la página
  - Campo **textarea** para contenido en Markdown
- Botón para **guardar** la página
- Validaciones:
  - Si ya existe una entrada con ese título → mostrar **error**
  - Si es válido → guardar en disco y redirigir a la nueva entrada

### 5. Editar página

**En cada página de entrada:**
- Enlace para **editar** el contenido

**Funcionalidad:**
- Ir a página de edición con textarea
- El textarea debe estar **pre-rellenado** con el contenido Markdown actual
- Botón para **guardar cambios**
- Al guardar → redirigir a la página de la entrada

### 6. Página aleatoria

**Ruta:** Botón "Página aleatoria" en la barra lateral

**Funcionalidad:**
- Redirigir a una entrada de enciclopedia **aleatoria**

---

## Conversión Markdown → HTML

### Opción 1: Usando biblioteca externa (recomendado)

**Librería:** `python-markdown2`

```bash
pip3 install markdown2
```

- Usar en la página de cada entrada
- Convertir Markdown a HTML antes de mostrar al usuario

### Opción 2: Desafío (sin librerías externas)

**Para usuarios avanzados:**

Implementar conversión manualmente usando **expresiones regulares** en Python

**Elementos soportados:**
- ✅ Encabezados
- ✅ Texto en negrita
- ✅ Listas desordenadas
- ✅ Enlaces
- ✅ Párrafos

---

## Resumen de funcionalidades

| Funcionalidad | Prioridad |
|---|---|
| Página de entrada | 🔴 Requerida |
| Índice con links | 🔴 Requerida |
| Búsqueda | 🔴 Requerida |
| Nueva página | 🔴 Requerida |
| Editar página | 🔴 Requerida |
| Página aleatoria | 🔴 Requerida |
| Conversión Markdown → HTML | 🔴 Requerida |
