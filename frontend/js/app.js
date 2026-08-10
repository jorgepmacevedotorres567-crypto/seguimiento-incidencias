// La URL de la API se resuelve en tiempo de ejecución: en producción (Podman)
// Nginx expone /api y lo redirige (proxy_pass) al contenedor incident-backend.
const API_URL = "/api/incidencias";

const form = document.getElementById("incidencia-form");
const idField = document.getElementById("incidencia-id");
const tituloField = document.getElementById("titulo");
const descripcionField = document.getElementById("descripcion");
const categoriaField = document.getElementById("categoria");
const prioridadField = document.getElementById("prioridad");
const estadoField = document.getElementById("estado");
const submitBtn = document.getElementById("submit-btn");
const cancelBtn = document.getElementById("cancel-btn");
const formTitle = document.getElementById("form-title");
const mensajeDiv = document.getElementById("mensaje");
const tablaBody = document.getElementById("tabla-body");
const sinDatos = document.getElementById("sin-datos");
const refreshBtn = document.getElementById("refresh-btn");

function mostrarMensaje(texto, tipo) {
  mensajeDiv.textContent = texto;
  mensajeDiv.className = "mensaje " + tipo;
  mensajeDiv.hidden = false;
  setTimeout(() => { mensajeDiv.hidden = true; }, 4000);
}

function formatearFecha(fechaISO) {
  if (!fechaISO) return "-";
  const d = new Date(fechaISO);
  return d.toLocaleString("es-ES");
}

function limpiarFormulario() {
  form.reset();
  idField.value = "";
  formTitle.textContent = "Nueva incidencia";
  submitBtn.textContent = "Crear incidencia";
  cancelBtn.hidden = true;
}

async function cargarIncidencias() {
  try {
    const resp = await fetch(API_URL);
    if (!resp.ok) throw new Error("Error al obtener incidencias");
    const datos = await resp.json();
    renderizarTabla(datos);
  } catch (err) {
    mostrarMensaje("No se pudieron cargar las incidencias: " + err.message, "error");
  }
}

function renderizarTabla(incidencias) {
  tablaBody.innerHTML = "";
  sinDatos.hidden = incidencias.length !== 0;

  incidencias.forEach((inc) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${inc.id}</td>
      <td>${escapeHtml(inc.titulo)}</td>
      <td>${escapeHtml(inc.categoria)}</td>
      <td><span class="badge prioridad-${inc.prioridad}">${inc.prioridad}</span></td>
      <td><span class="badge estado-${inc.estado.replace(" ", ".")}">${inc.estado}</span></td>
      <td>${formatearFecha(inc.fecha_actualizacion)}</td>
      <td class="acciones">
        <button type="button" class="editar" data-id="${inc.id}">Editar</button>
        <button type="button" class="eliminar" data-id="${inc.id}">Eliminar</button>
      </td>
    `;
    tablaBody.appendChild(tr);
  });

  document.querySelectorAll(".editar").forEach((btn) => {
    btn.addEventListener("click", () => editarIncidencia(btn.dataset.id));
  });
  document.querySelectorAll(".eliminar").forEach((btn) => {
    btn.addEventListener("click", () => eliminarIncidencia(btn.dataset.id));
  });
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

async function editarIncidencia(id) {
  try {
    const resp = await fetch(`${API_URL}/${id}`);
    if (!resp.ok) throw new Error("Incidencia no encontrada");
    const inc = await resp.json();

    idField.value = inc.id;
    tituloField.value = inc.titulo;
    descripcionField.value = inc.descripcion;
    categoriaField.value = inc.categoria;
    prioridadField.value = inc.prioridad;
    estadoField.value = inc.estado;

    formTitle.textContent = `Editar incidencia #${inc.id}`;
    submitBtn.textContent = "Guardar cambios";
    cancelBtn.hidden = false;
    window.scrollTo({ top: 0, behavior: "smooth" });
  } catch (err) {
    mostrarMensaje(err.message, "error");
  }
}

async function eliminarIncidencia(id) {
  if (!confirm(`¿Eliminar la incidencia #${id}?`)) return;
  try {
    const resp = await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    if (resp.status !== 204) throw new Error("No se pudo eliminar la incidencia");
    mostrarMensaje("Incidencia eliminada correctamente", "exito");
    cargarIncidencias();
  } catch (err) {
    mostrarMensaje(err.message, "error");
  }
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    titulo: tituloField.value.trim(),
    descripcion: descripcionField.value.trim(),
    categoria: categoriaField.value.trim(),
    prioridad: prioridadField.value,
    estado: estadoField.value,
  };

  const id = idField.value;
  const esEdicion = Boolean(id);
  const url = esEdicion ? `${API_URL}/${id}` : API_URL;
  const method = esEdicion ? "PUT" : "POST";

  try {
    const resp = await fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!resp.ok) {
      const errData = await resp.json().catch(() => ({}));
      throw new Error(errData.detail || "Error al guardar la incidencia");
    }

    mostrarMensaje(esEdicion ? "Incidencia actualizada" : "Incidencia creada", "exito");
    limpiarFormulario();
    cargarIncidencias();
  } catch (err) {
    mostrarMensaje(err.message, "error");
  }
});

cancelBtn.addEventListener("click", limpiarFormulario);
refreshBtn.addEventListener("click", cargarIncidencias);

cargarIncidencias();
