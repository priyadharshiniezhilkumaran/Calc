# Ex.06 Design of a Standard Calculator
## Date:18/12/26

## AIM:
To design a web application for a standard calculator with minimum five operations using JavaScript.

## DESIGN STEPS:

### Step 1:
Clone the github repository and create Django admin interface.

### Step 2:
Change settings.py file to allow request from all hosts.

### Step 3:
Use CSS for creating attractive colors.

### Step 4:
Write JavaScript program for implementing five different operations.

### Step 5:
Validate the HTML and CSS code.

### Step 6:
Publish the website in Localhost.

## PROGRAM :
```
calculator.html
{% load static %}
<html>
    <head>
        <title>Calculator</title>
        <link rel="stylesheet" href="{% static 'myapp/css.css' %}">
        <script src="{% static 'myapp/jscode.js' %}"></script>


    </head>
    <body align="center">
        
        <div class="calculator">
            <h1>Calculator</h1>
            <h2>priyadharshini E(26013770)</h2>

            <div class="container">
                <input type="text" id="display" disabled>
                <br><br>
                <div class="parent">

                

                    
                    <div class="child"><button onclick="append('7')">7</button></div>
                    <div class="child"><button onclick="append('8')">8</button></div>
                    <div class="child"><button onclick="append('9')">9</button></div>
                    <div class="child"><button onclick="append('/')">/</button></div>

                    
                    <div class="child"><button onclick="append('4')">4</button></div>
                    <div class="child"><button onclick="append('5')">5</button></div>
                    <div class="child"><button onclick="append('6')">6</button></div>
                    <div class="child"><button onclick="append('*')">*</button></div>

                    
                    <div class="child"><button onclick="append('1')">1</button></div>
                    <div class="child"><button onclick="append('2')">2</button></div>
                    <div class="child"><button onclick="append('3')">3</button></div>
                    <div class="child"><button onclick="append('-')">-</button></div>

                    
                    <div class="child"><button onclick="append('0')">0</button></div>
                    <div class="child"><button onclick="Clear();">AC</button></div>
                    <div class="child"><button onclick="Result();">=</button></div>
                    <div class="child"><button onclick="append('+')">+</button></div>

                </div>
            </div>
        </div>
    </body>
</html>

css.css

.container
{
    border:3px solid red;
    width:215px;
    padding:15px;
    background:linear-gradient(45deg,blue,pink);
    border-radius:10px;
    margin:auto;
}
.parent
{
    display:flex;
    flex-wrap:wrap;
    justify-content:space-evenly;

}
button
{
    width:45px;
    height:45px;
    border:2px solid red;
    border-radius:50%;
}

jscode.js

function append(x)
{
    document.getElementById('display').value += x;
}
function Result()
{
    var expr = document.getElementById('display').value;
    document.getElementById('display').value = eval(expr);
    
}
function Clear()
{
    document.getElementById('display').value = '';
}

```

## OUTPUT:
![alt text](<Screenshot (49).png>)
![alt text](<Screenshot (48).png>)

## RESULT:
The program for designing a standard calculator using HTML, CSS and JavaScript is executed successfully.
