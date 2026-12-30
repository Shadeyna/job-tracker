const select = document.getElementById("theme-select"); // finds the drop-down

const saved = localStorage.getItem("theme") || "green"; // stores the chosen theme or green by default
document.documentElement.setAttribute("data-theme", saved);
select.value = saved;

select.addEventListener("change", function () { // when the colour changes run the funtion
    const theme = select.value;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("theme", theme);
});