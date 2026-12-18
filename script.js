const logo = document.getElementById('logo');

logo.addEventListener("animationend", () => {
    logo.style.animation = "disappear 0.1s ease-in-out forwards"; // 2.5

    logo.addEventListener("animationend", () => {
        document.getElementById('startup').remove();
        document.getElementById('main').style.display = "block";
    }, { once: true })
}, { once: true });
