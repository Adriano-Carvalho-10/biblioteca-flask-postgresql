// Some forms could use small JS enhancements here.
// Exemplo: esconder a mensagem de flash automaticamente após alguns segundos.
document.addEventListener("DOMContentLoaded", () => {
    const flash = document.querySelector(".flash");
    if (flash) {
        setTimeout(() => {
            flash.style.display = "none";
        }, 4000);
    }
});
