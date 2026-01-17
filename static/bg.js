document.body.style.background =
"linear-gradient(270deg, #020617, #0f172a, #020617)";
document.body.style.backgroundSize = "600% 600%";
document.body.style.animation = "bg 10s ease infinite";

const style = document.createElement("style");
style.innerHTML = `
@keyframes bg {
    0% {background-position:0% 50%}
    50% {background-position:100% 50%}
    100% {background-position:0% 50%}
}`;
document.head.appendChild(style);
