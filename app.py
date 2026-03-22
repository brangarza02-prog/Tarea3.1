import streamlit as st
from collections import deque

# 1. Representación del grafo (de tu presentación)
red_social = {
    'Tú': ['Ana', 'Beto'],
    'Ana': ['Tú', 'Carlos', 'Diana'],
    'Beto': ['Tú', 'Elena'],
    'Carlos': ['Ana'],
    'Diana': ['Ana', 'Facundo'],
    'Elena': ['Beto'],
    'Facundo': ['Diana']
}

# 2. Función BFS (unificada de tus capturas)
def encontrar_ruta_bfs(grafo, inicio, objetivo):
    # Usamos una cola que guarda el camino recorrido hasta cada nodo
    cola = deque([[inicio]])
    visitados = set([inicio])

    while cola:
        # Sacamos el primer camino de la cola (nivel actual)
        camino = cola.popleft()
        nodo_actual = camino[-1]

        # Si llegamos al objetivo, devolvemos el camino completo
        if nodo_actual == objetivo:
            return camino

        # Exploramos los "amigos" del nodo actual
        for vecino in grafo.get(nodo_actual, []):
            if vecino not in visitados:
                visitados.add(vecino)
                # Creamos un nuevo camino extendido y lo añadimos a la cola
                nuevo_camino = list(camino)
                nuevo_camino.append(vecino)
                cola.append(nuevo_camino)
    return None

# 3. Interfaz de Streamlit
st.title("Visualizador de BFS: Red Social")
st.write("Esta aplicación encuentra la ruta más corta entre dos personas usando Breadth-First Search.")

# Sidebar para selección de nodos
st.sidebar.header("Configuración de búsqueda")
nodos_disponibles = list(red_social.keys())

origen = st.sidebar.selectbox("Selecciona el punto de partida:", nodos_disponibles, index=0)
destino = st.sidebar.selectbox("Selecciona el objetivo:", nodos_disponibles, index=6)

if st.button("Buscar conexión más corta"):
    ruta = encontrar_ruta_bfs(red_social, origen, destino)
    
    if ruta:
        st.success(f"¡Ruta encontrada!")
        # Mostrar la ruta con flechas
        st.subheader(" -> ".join(ruta))
        
        # Explicación del nivel
        st.info(f"La distancia entre {origen} y {destino} es de {len(ruta)-1} saltos.")
    else:
        st.error("No existe una conexión entre estas personas.")

# Visualización del Grafo (Opcional - Texto plano)
with st.expander("Ver estructura de la red (Grafo)"):
    st.json(red_social)