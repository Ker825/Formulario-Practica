document.addEventListener("DOMContentLoaded", () => {
    const linkError = (el, shown) => {
        const errorId = el.dataset.error;
        if (!errorId) {
            return;
        }
        const errorEl = document.getElementById(errorId);
        if (errorEl) {
            errorEl.hidden = !shown;
        }
        const ids = (el.getAttribute("aria-describedby") || "")
            .split(/\s+/)
            .filter((id) => id && id !== errorId);
        if (shown) {
            ids.push(errorId);
        }
        if (ids.length) {
            el.setAttribute("aria-describedby", ids.join(" "));
        } else {
            el.removeAttribute("aria-describedby");
        }
    };

    const setFieldState = (el, invalid, message) => {
        el.setAttribute("aria-invalid", invalid ? "true" : "false");
        const errorId = el.dataset.error;
        if (errorId && message !== undefined) {
            const errorEl = document.getElementById(errorId);
            if (errorEl) {
                errorEl.textContent = message;
            }
        }
        linkError(el, invalid);
    };

    const validateContactoField = (el) => {
        if (el.id === "nombre") {
            const ok = el.value.trim().length > 0;
            setFieldState(el, !ok, ok ? "" : "Escribe tu nombre antes de enviar.");
            return ok;
        }
        if (el.id === "telefono") {
            const value = el.value.trim();
            const ok = !value || /^\d{10}$/.test(value);
            setFieldState(
                el,
                !ok,
                ok ? "" : "El teléfono debe tener exactamente 10 dígitos numéricos."
            );
            return ok;
        }
        return true;
    };

    const contactoForm = document.getElementById("formulario-contacto");
    if (contactoForm) {
        const errorBox = document.getElementById("error-cliente");
        const submitBtn = document.getElementById("btn-enviar");
        const nombreInput = document.getElementById("nombre");
        const telefonoInput = document.getElementById("telefono");

        [nombreInput, telefonoInput].filter(Boolean).forEach((el) => {
            el.setAttribute("aria-invalid", "false");
            el.addEventListener("blur", () => {
                if (el.value.trim() !== "" || el.hasAttribute("required")) {
                    validateContactoField(el);
                }
            });
            el.addEventListener("input", () => {
                if (el.getAttribute("aria-invalid") === "true") {
                    validateContactoField(el);
                }
            });
        });

        contactoForm.addEventListener("submit", (event) => {
            if (errorBox) {
                errorBox.hidden = true;
                errorBox.textContent = "";
            }

            const nombreOk = nombreInput ? validateContactoField(nombreInput) : true;
            const telefonoOk = telefonoInput ? validateContactoField(telefonoInput) : true;

            if (!nombreOk || !telefonoOk) {
                event.preventDefault();
                const firstInvalid = !nombreOk ? nombreInput : telefonoInput;
                if (errorBox) {
                    errorBox.textContent = !nombreOk
                        ? "Escribe tu nombre antes de enviar el formulario."
                        : "El teléfono debe tener exactamente 10 dígitos numéricos.";
                    errorBox.hidden = false;
                }
                if (firstInvalid) {
                    firstInvalid.focus();
                }
                return;
            }

            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.textContent = submitBtn.dataset.loadingText || "Enviando...";
            }
        });
    }

    document.querySelectorAll("form[data-loading-form]").forEach((form) => {
        if (form.id === "formulario-contacto") {
            return;
        }
        form.addEventListener("submit", () => {
            const btn = form.querySelector('button[type="submit"]');
            if (btn) {
                btn.disabled = true;
                btn.textContent = btn.dataset.loadingText || "Procesando...";
            }
        });
    });
});
