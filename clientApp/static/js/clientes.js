function openCreateModal() {
    document.getElementById("modalTitle").innerText = "Agregar Cliente";

    const form = document.getElementById("clienteForm");
    form.action = "/client_create/";
    form.reset();
}

function openEditModal(id, nombre, email, telefono, idPais) {
    document.getElementById("modalTitle").innerText = "Editar Cliente";

    const form = document.getElementById("clienteForm");
    form.action = "/client_edit/" + id + "/";

    document.getElementById("name").value = nombre;
    document.getElementById("email").value = email;
    document.getElementById("phone").value = telefono;
    document.getElementById("idPais").value = String(idPais);

}

function showToast(message) {
   const toastE1 = document.getElementById("toast");
   const toastBody = toastE1.querySelector(".toast-body");
   toastBody.textContent = message;

   const toast = new bootstrap.Toast(toastE1,
    {
        delay: 3000
    }
   );
   toast.show();
}