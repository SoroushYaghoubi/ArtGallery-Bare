const btn = document.getElementById("sucker");
const createBtn = document.getElementById("create");
const deleteBtn = document.getElementById("delete");


if (createBtn) createBtn.onclick = async () => {
    const res = await fetch("/db/create", { method: "POST" });
    console.log(res.json());
};

if (btn) btn.onclick = async () => {
    const res = await fetch("/hi");
    const data = await res.json();
    document.body.insertAdjacentHTML("beforeend", `<p>${data.response}</p>`);
};