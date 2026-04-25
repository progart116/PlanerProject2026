function Select_Note(id)
{
    row_list = document.getElementsByClassName("row");
    row = document.getElementById(id);
    for (let item of row_list)
    {
        item.style.color = "#ffffff";
        item.style.background = "#00000000";
    }
    row.style.color = "#000000";
    row.style.background = "#00ff00";
}