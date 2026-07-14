from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Simple spam keywords
spam_keywords = [
    "win", "winner", "lottery", "free", "prize", "cash", "offer",
    "urgent", "claim", "gift", "click", "money", "reward",
    "congratulations", "loan", "bitcoin", "crypto", "limited",
    "discount", "bonus"
]

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Spam Email Detection System</title>
    <style>
        body{
            font-family:Arial,sans-serif;
            background:#1e3c72;
            background:linear-gradient(to right,#1e3c72,#2a5298);
            margin:0;
        }

        .container{
            width:70%;
            margin:40px auto;
            background:white;
            padding:30px;
            border-radius:10px;
            box-shadow:0 0 15px rgba(0,0,0,.3);
        }

        h1{
            text-align:center;
            color:#0d6efd;
        }

        textarea{
            width:100%;
            height:220px;
            padding:15px;
            font-size:16px;
            border-radius:8px;
            border:2px solid #ccc;
            resize:none;
        }

        button{
            width:100%;
            padding:14px;
            margin-top:20px;
            background:#0d6efd;
            color:white;
            border:none;
            font-size:18px;
            border-radius:8px;
            cursor:pointer;
        }

        button:hover{
            background:#084298;
        }

        #result{
            margin-top:20px;
            font-size:24px;
            font-weight:bold;
            text-align:center;
        }

        .spam{
            color:red;
        }

        .safe{
            color:green;
        }

        footer{
            margin-top:25px;
            text-align:center;
            color:gray;
        }
    </style>
</head>

<body>

<div class="container">

<h1>📧 Spam Email Detection System</h1>

<textarea id="email" placeholder="Paste your email here..."></textarea>

<button onclick="detectSpam()">Detect Spam</button>

<div id="result"></div>

<footer>
Python + Flask + HTML + CSS + JavaScript
</footer>

</div>

<script>

function detectSpam(){

let email=document.getElementById("email").value;

fetch("/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
email:email
})

})

.then(response=>response.json())

.then(data=>{

let result=document.getElementById("result");

if(data.status=="Spam"){

result.className="spam";
result.innerHTML="🚫 SPAM EMAIL<br>Spam Score : "+data.score+"%";

}
else{

result.className="safe";
result.innerHTML="✅ SAFE EMAIL<br>Spam Score : "+data.score+"%";

}

});

}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    text = data.get("email","").lower()

    count = 0

    found = []

    for word in spam_keywords:
        if word in text:
            count += 1
            found.append(word)

    score = min(count * 15, 100)

    if score >= 30:
        status = "Spam"
    else:
        status = "Safe"

    return jsonify({
        "status": status,
        "score": score,
        "keywords": found
    })

if __name__ == "__main__":
    app.run(debug=True)