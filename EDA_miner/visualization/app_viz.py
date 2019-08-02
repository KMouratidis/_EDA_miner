from dash import Dash

from redis import Redis


r = Redis()

# TODO: FIX THIS. These need to be parameters to a high-level module
external_stylesheets = ["https://use.fontawesome.com/releases/v5.8.1/css/all.css",
                        "https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"]

app = Dash(__name__, external_stylesheets=external_stylesheets,
           requests_pathname_prefix="/viz/",
           assets_external_path="http://127.0.0.1:8000/static/")

app.config["suppress_callback_exceptions"] = True

app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
    
        <!-- Global site tag (gtag.js) - Google Analytics -->
        <script async src="https://www.googletagmanager.com/gtag/js?id=UA-143785705-1"></script>
        <script>
          window.dataLayer = window.dataLayer || [];
          function gtag(){dataLayer.push(arguments);}
          gtag('js', new Date());
    
          gtag('config', 'UA-143785705-1');
        </script>

        <link rel="stylesheet" type="text/css", href="/static/css/10_plotly_base.css"> </link>
        <link rel="stylesheet" type="text/css", href="/static/css/20_styles.css"> </link>
        <link rel="stylesheet" type="text/css", href="/static/css/30_styles.css"> </link>


        <script src="https://code.jquery.com/jquery-3.3.1.slim.min.js" integrity="sha384-q8i/X+965DzO0rT7abK41JStQIAqVgRVzpbzo5smXKp4YfRvH+8abtTE1Pi6jizo" crossorigin="anonymous"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.14.7/umd/popper.min.js" integrity="sha384-UO2eT0CpHqdSJQ6hJty5KVphtPhzWj9WO1clHTMGa3JDZwrnQq4sF86dIHNDz0W1" crossorigin="anonymous"></script>
        <script src="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/js/bootstrap.min.js" integrity="sha384-JjSmVgyd0p3pXB1rRibZUAYoIIy6OrQ6VrjIEaFf/nJGzIxFDsf4x0xIM+B07jRM" crossorigin="anonymous"></script>
        <script src="https://cdn.jsdelivr.net/npm/react-dom@15.4.2/dist/react-dom.min.js"></script>
        {%metas%}
        <title>EDA Miner</title>
        {%favicon%}
        {%css%}
    </head>
    <body>
    
        <div style="height: 100%">
            <div id="sidenav" class="sidenav">
        
                <img src="/static/images/y2d.png" id="app_logo"></img>
        
                <a href="javascript:void(0)" class="closebtn" onclick="closeNav()">&times;</a>
                <a href="#">About</a>
                <a href="#">Services</a>
                <a href="#">Clients</a>
                <a href="#">Contact</a>
        
            </div>
            

            
            <style>
                /* https://www.w3schools.com/howto/howto_js_sidenav.asp */            
    
                /* The side navigation menu */
                .sidenav {
                  height: 100%; /* 100% Full-height */
                  width: 0; /* 0 width - change this with JavaScript */
                  position: fixed; /* Stay in place */
                  z-index: 1; /* Stay on top */
                  top: 0; /* Stay at the top */
                  left: 0;
                  background-color: #111; /* Black*/
                  overflow-x: hidden; /* Disable horizontal scroll */
                  padding-top: 60px; /* Place content 60px from the top */
                  transition: 0.5s; /* 0.5 second transition effect to slide in the sidenav */
                }
                
                /* The navigation menu links */
                .sidenav a {
                  padding: 8px 8px 8px 32px;
                  text-decoration: none;
                  font-size: 25px;
                  color: #818181;
                  display: block;
                  transition: 0.3s;
                }
                
                /* When you mouse over the navigation links, change their color */
                .sidenav a:hover {
                  color: #f1f1f1;
                }
                
                /* Position and style the close button (top right corner) */
                .sidenav .closebtn {
                  position: absolute;
                  top: 0;
                  right: 25px;
                  font-size: 36px;
                  margin-left: 50px;
                }
                
                /* Style page content - use this if you want to push the page content to the right when you open the side navigation */
                #main {
                  transition: margin-left .5s;
                  padding: 20px;
                }
                
                /* On smaller screens, where height is less than 450px, change the style of the sidenav (less padding and a smaller font size) */
                @media screen and (max-height: 450px) {
                  .sidenav {padding-top: 15px;}
                  .sidenav a {font-size: 18px;}
                }

            
            </style>
            
            
            <span onclick="openNav()">
                <i class="fas fa-angle-double-right" style="font-size: 22px;"></i>
            </span>
            
            
            
            <div id="dash_content" class="app0">
                {%app_entry%}
            </div>
        </div>

        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
            
            
            <script>
                /* Set the width of the side navigation to 250px and the left margin of the page content to 250px */
                function openNav() {
                  document.getElementById("sidenav").style.width = "250px";
                  document.getElementById("dash_content").style.marginLeft = "250px";
                }
                
                /* Set the width of the side navigation to 0 and the left margin of the page content to 0 */
                function closeNav() {
                  document.getElementById("sidenav").style.width = "0";
                  document.getElementById("dash_content").style.marginLeft = "0";
                }
            </script>
            
            
        </footer>
    </body>
</html>
'''