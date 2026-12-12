document.addEventListener("DOMContentLoaded", () => {
    // Show / hide password fields
    document.querySelectorAll("[data-toggle]").forEach((button) => {
        button.addEventListener("click", () => {
            const input = document.getElementById(button.dataset.toggle);
            if (!input) return;
            const isPassword = input.type === "password";
            input.type = isPassword ? "text" : "password";
            button.textContent = isPassword ? "Hide" : "Show";
        });
    });

    // Profile picture preview
    const pictureInput = document.getElementById("profile_picture");
    const avatarPreview = document.getElementById("avatarPreview");
    if (pictureInput && avatarPreview) {
        pictureInput.addEventListener("change", () => {
            const file = pictureInput.files[0];
            if (!file) return;
            if (!file.type.startsWith("image/")) {
                alert("Please choose an image file.");
                pictureInput.value = "";
                return;
            }
            const reader = new FileReader();
            reader.onload = (event) => {
                avatarPreview.style.backgroundImage = `url("${event.target.result}")`;
                avatarPreview.textContent = "";
            };
            reader.readAsDataURL(file);
        });
    }

    // Confirm password validation
    const registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", (event) => {
            const password = document.getElementById("password");
            const confirm = document.getElementById("confirm_password");
            if (password.value !== confirm.value) {
                event.preventDefault();
                confirm.setCustomValidity("Passwords do not match.");
                confirm.reportValidity();
            } else {
                confirm.setCustomValidity("");
            }
        });
        const confirm = document.getElementById("confirm_password");
        confirm.addEventListener("input", () => confirm.setCustomValidity(""));
    }
});
