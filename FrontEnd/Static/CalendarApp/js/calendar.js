function CreateCalendar(month, year)
{
    dayOfWeekList = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"];
    
    var calendarDiv = document.querySelector(".month-calendar");
    while (calendarDiv.firstChild) { calendarDiv.removeChild(calendarDiv.firstChild); }
    
    var tableElement = document.createElement("table");
    tableElement.classList.add("calendar-table");

    //#region month and year

    var rowMonthYearElement = document.createElement("tr");
    rowMonthYearElement.classList.add("calendar-month-year-row");
    
    var prevYearColumnElement = document.createElement("th");
    var prevMonthColumnElement = document.createElement("th");
    var monthYearColumnElement = document.createElement("th");
    var nextMonthColumnElement = document.createElement("th");
    var nextYearColumnElement = document.createElement("th");

    prevYearColumnElement.classList.add("calendar-prev-year-cell");
    prevMonthColumnElement.classList.add("calendar-prev-month-cell");
    monthYearColumnElement.classList.add("calendar-month-year-cell");
    nextMonthColumnElement.classList.add("calendar-next-month-cell");
    nextYearColumnElement.classList.add("calendar-next-year-cell");

    prevYearColumnElement.addEventListener('click', () => { PrevYear(month, year); });
    prevMonthColumnElement.addEventListener('click', () => { PrevMonth(month, year); });
    nextMonthColumnElement.addEventListener('click', () => { NextMonth(month, year); });
    nextYearColumnElement.addEventListener('click', () => { NextYear(month, year); });

    monthYearColumnElement.colSpan = 3;
    
    prevYearColumnElement.innerHTML = "<=";
    prevMonthColumnElement.innerHTML = "<-";
    monthYearColumnElement.innerHTML = `${GetRusValueMonth(month)} ${year}`;
    nextMonthColumnElement.innerHTML = "->";
    nextYearColumnElement.innerHTML = "=>";

    rowMonthYearElement.appendChild(prevYearColumnElement)
    rowMonthYearElement.appendChild(prevMonthColumnElement)
    rowMonthYearElement.appendChild(monthYearColumnElement)
    rowMonthYearElement.appendChild(nextMonthColumnElement)
    rowMonthYearElement.appendChild(nextYearColumnElement)

    tableElement.appendChild(rowMonthYearElement);

    //#endregion

    //#region days of week

    var rowHeaderElement = document.createElement("tr");
    rowHeaderElement.classList.add("calendar-header-row");

    for (var headerColumn = 0; headerColumn < 7; headerColumn++)
    {
        var headerColumnElement = document.createElement("th");
        headerColumnElement.classList.add("day-of-week-header-row");
        headerColumnElement.innerHTML = dayOfWeekList[headerColumn];
        rowHeaderElement.appendChild(headerColumnElement)
    }

    tableElement.appendChild(rowHeaderElement);

    //#endregion

    for (var row = 0; row < 6; row++)
    {
        var rowElement = document.createElement("tr");
        rowElement.classList.add("calendar-row");

        for (var column = 0; column < 7; column++)
        {
            var columnElement = document.createElement("td");
            columnElement.classList.add("calendar-cell");
            var day = GetDay(row + 1, column + 1, month, year);
            columnElement.addEventListener('click', (cell) => { SelectDay(cell.target.innerHTML); });
            columnElement.addEventListener('dblclick', (cell) => { ShowEventsByDay(cell.target.innerHTML, month, year); });
            columnElement.innerHTML = day;
            rowElement.appendChild(columnElement);
        }

        tableElement.appendChild(rowElement);
    }

    calendarDiv.appendChild(tableElement);

}



function GetIntDayOfWeek(year, month, day)
{
    dayOfWeekListEng = { "Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 7 }
    return dayOfWeekListEng[new Date(year, month, day).toLocaleString('en-US', {weekday:'long'})];
}



function GetDaysInMonth(year, month)
{
    if (month < 11) { return new Date(year, month + 1, 0).getDate(); }
    else { return new Date(year + 1, 0, 0).getDate(); }
}



function GetDay(weekNumber, dayOfWeekInt, month, year)
{
    numberWeek = 1;
    for (var day = 1; day <= GetDaysInMonth(year, month); day ++)
    {
        if (weekNumber == numberWeek && dayOfWeekInt == GetIntDayOfWeek(year, month, day)) return day;
        if (GetIntDayOfWeek(year, month, day) == 7 && day > 1) numberWeek++;
    }
    return "";

}



function GetRusValueMonth(month)
{
    values = {
        0: "Январь",
        1: "Февраль",
        2: "Март",
        3: "Апрель",
        4: "Май",
        5: "Июнь",
        6: "Июль",
        7: "Август",
        8: "Сентябрь",
        9: "Октябрь",
        10: "Ноябрь",
        11: "Декабрь"
    }

    return values[month];
}



function PrevMonth(month, year)
{
    if (month > 0) CreateCalendar(month - 1, year);
    else CreateCalendar(11, year - 1);
}



function NextMonth(month, year)
{
    if (month < 11) CreateCalendar(month + 1, year);
    else CreateCalendar(0, year + 1);
}



function PrevYear(month, year)
{
    CreateCalendar(month, year - 1);
}



function NextYear(month, year)
{
    CreateCalendar(month, year + 1);
}



function SelectDay(day)
{
    cells = document.getElementsByClassName("calendar-cell");
    for (var cell of cells)
    {
        cell.style.backgroundColor = "transparent";
        if (cell.innerHTML == day && day != "") cell.style.backgroundColor = "#b0ff9084";
    }
}



function ShowEventsByDay(day, month, year)
{
    var currentUrl = window.location.href;
    indexGetRequest = currentUrl.indexOf("?", 0);
    if (indexGetRequest > -1) currentUrl = currentUrl.substring(0, indexGetRequest)
    location.assign(`${currentUrl}?year=${year}&month=${month + 1}&day=${day}`);
}


