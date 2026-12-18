const logo = document.getElementById('logo');

logo.addEventListener("animationend", () => {
    logo.style.animation = "disappear 2.5s ease-in-out forwards";

    logo.addEventListener("animationend", () => {
        document.getElementById('startup').remove();
        document.getElementById('main').style.display = "block";
    }, { once: true })
}, { once: true });
