let obras = [];

function agregarObra() {
    const contenedor = document.getElementById("contenedor-obras");

    const index = obras.length;

    obras.push({
        fecha_entrega: "",
        jefe: "",
        distrito: "",
        hora_llegada: "",
        nombre: "",
        materiales: []
    });

    const div = document.createElement("div");
    div.style.border = "2px solid black";
    div.style.padding = "10px";
    div.style.margin = "10px 0";

    div.innerHTML = `
        <h3>Obra ${index + 1}</h3>

        Fecha Entrega: <input type="text" onchange="actualizar(${index}, 'fecha_entrega', this.value)"><br><br>
        Jefe Terreno: <input type="text" onchange="actualizar(${index}, 'jefe', this.value)"><br><br>
        Distrito: <input type="text" onchange="actualizar(${index}, 'distrito', this.value)"><br><br>
        Hora Llegada: <input type="text" onchange="actualizar(${index}, 'hora_llegada', this.value)"><br><br>
        Nombre Obra: <input type="text" onchange="actualizar(${index}, 'nombre', this.value)"><br><br>

        <button onclick="agregarMaterial(${index})">➕ Agregar Material</button>

        <ul id="materiales-${index}"></ul>
    `;

    contenedor.appendChild(div);
}

function actualizar(index, campo, valor) {
    obras[index][campo] = valor;
}

function agregarMaterial(index) {
    const material = prompt("Ingrese material:");
    if (material) {
        obras[index].materiales.push(material);

        const lista = document.getElementById(`materiales-${index}`);
        const item = document.createElement("li");
        item.textContent = material;
        lista.appendChild(item);
    }
}

async function generarPDF() {
    const response = await fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ obras: obras })
    });

    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);

    const a = document.createElement("a");
    a.href = url;
    a.download = "requerimientos.pdf";
    a.click();
}