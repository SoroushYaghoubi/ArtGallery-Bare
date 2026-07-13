const btn = document.getElementById("sucker");

if (btn) btn.onclick = async () => {
    const res = await fetch("/hi");
    const data = await res.json();
    document.body.insertAdjacentHTML("beforeend", `<p>${data.response}</p>`);
};