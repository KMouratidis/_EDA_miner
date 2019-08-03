/* Set the width of the side navigation to 200px and the left margin of the page content to 250px */
function openNav() {
    document.getElementById("sidenav").style.width = "220px";
    document.getElementById("dash_content").style.marginLeft = "220px";
    document.getElementById("open_menu").style.display = "none";
}

/* Set the width of the side navigation to 0 and the left margin of the page content to 0 */
function closeNav() {
    document.getElementById("sidenav").style.width = "0";
    document.getElementById("dash_content").style.marginLeft = "0";
    document.getElementById("open_menu").style.display = "inline-block";
    document.getElementById("open_menu2").style.display = "none";
    document.getElementById("open_menu2").style.opacity = "0";
}

/* Set the width of the side navigation to 250px and the left margin of the page content to 250px */
function openNav2() {
    document.getElementById("sidenav2").style.width = "250px";
    document.getElementById("dash_content").style.marginLeft = "470px";
    document.getElementById("open_menu2").style.display = "none";
    document.getElementById("closebtn").style.display = "none";
    document.getElementById("open_menu2").style.opacity = "0";
}

/* Set the width of the side navigation to 0 and the left margin of the page content to 0 */
function closeNav2() {
    document.getElementById("sidenav2").style.width = "0";
    document.getElementById("dash_content").style.marginLeft = "220px";
    document.getElementById("open_menu2").style.display = "inline-block";
    document.getElementById("open_menu2").style.opacity = "1";
    document.getElementById("closebtn").style.display = "inline-block"
}


/* Start with the navbar open */
openNav();