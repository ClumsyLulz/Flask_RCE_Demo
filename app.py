from flask import Flask, request
import os
import subprocess

app = Flask(__name__)

# Insecure route (Red Team)
@app.route("/run")
def run():
    cmd = request.args.get("cmd", "")
    os.system("echo " + cmd)  # Intentionally unsafe
    return f"<pre style='color:red'>[Red Team] Ran: {cmd}</pre>"

# Secure route (Blue Team)
@app.route("/safe")
def safe_run():
    cmd = request.args.get("cmd", "")
    subprocess.run(["echo", cmd])  # Safe
    return f"<pre style='color:lime'>[Blue Team] Echoed: {cmd}</pre>"

# Landing page with hacker aesthetic
@app.route("/")
def index():
    return """
    <!DOCTYPE html>
<html>
<head>
    <title>RCE Demo</title> 
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            background: #000;
            color: #fff;
            font-family: 'Courier New', monospace;
            margin: 0;
            padding: 0;
            overflow-x: hidden;
            background-image: linear-gradient(rgba(255, 0, 0, 0.1), rgba(255, 0, 0, 0.1)), url('data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"%3E%3Crect x="0" y="0" width="100" height="100" fill="none" stroke="%23ff0000" stroke-width="0.5" /%3E%3C/svg%3E');
            background-size: cover, 50px 50px;
        }
        h1 {
            text-align: center;
            font-size: 2.5em;
            color: #fff;
            text-shadow: 0 0 10px #fff, 0 0 20px #fff;
            margin: 40px 0;
            animation: glitch 2s linear infinite;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        .box {
            background: rgba(255, 0, 0, 0.05);
            border: 2px solid #ff0000;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
            box-shadow: 0 0 15px #ff0000, 0 0 25px #ff0000;
            transition: transform 0.3s, box-shadow 0.3s;
        }
        .box:hover {
            transform: translateY(-5px);
            box-shadow: 0 0 25px #ff0000, 0 0 35px #ff0000;
        }
        h2 {
            color: #fff;
            text-shadow: 0 0 5px #fff;
            margin-top: 0;
        }
        p {
            font-size: 1.1em;
            line-height: 1.5;
            color: #fff;
            text-shadow: 0 0 5px #fff;
        }
        a {
            color: #fff;
            text-decoration: none;
            border-bottom: 1px dashed #fff;
            text-shadow: 0 0 5px #fff;
            transition: color 0.3s;
        }
        a:hover {
            color: #ff0000;
            border-bottom: 1px solid #ff0000;
            text-shadow: 0 0 10px #ff0000;
        }
        .hak5-logo {
            text-align: center;
            margin-bottom: 20px;
        }
        .hak5-logo img {
            max-width: 150px;
            filter: drop-shadow(0 0 10px #ff0000);
        }
        .hidden-iframe {
            display: none;
        }
        @keyframes glitch {
            0% { transform: translate(0); }
            10% { transform: translate(-2px, 2px); }
            20% { transform: translate(2px, -2px); }
            30% { transform: translate(0); }
            100% { transform: translate(0); }
        }
        @media (max-width: 600px) {
            h1 { font-size: 1.8em; }
            .box { padding: 15px; }
            .container { padding: 10px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="hak5-logo">
            <img src="https://rcenvironment.de/images/rce-logo.png" alt="RCE Demo Logo">
        </div>
        <h1>RCE Demo</h1>
        <div class="box">
            <h2>Red Team ➝ Insecure Execution</h2>
            <p>Test your skills! Inject commands and see what havoc you can wreak:</p>
            <a href="/run?cmd=hello">/run?cmd=hello</a>
        </div>
        <div class="box">
            <h2>Blue Team ➝ Secured Execution</h2>
            <p>Check out how solid defensive coding stops injection in its tracks:</p>
            <a href="/safe?cmd=hello">/safe?cmd=hello</a>
        </div>
    </div>
    <div class="hidden-iframe">
        <iframe id="ytplayer" type="text/html" width="1" height="1"
            src="https://www.youtube.com/embed/outm3S8trH4?autoplay=1&mute=0&controls=0&showinfo=0&rel=0&volume=100"
            frameborder="0"></iframe>
    </div>
    <script src="https://www.youtube.com/iframe_api"></script>
    <script>
        // YouTube Iframe API setup
        let player;
        function onYouTubeIframeAPIReady() {
            player = new YT.Player('ytplayer', {
                events: {
                    'onReady': onPlayerReady
                }
            });
        }

        function onPlayerReady(event) {
            event.target.setVolume(100); // Set volume to 100%
            event.target.playVideo(); // Ensure video plays automatically
        }

        // Add subtle terminal-like cursor blink effect to links
        document.querySelectorAll('a').forEach(link => {
            link.addEventListener('mouseover', () => {
                link.style.textDecoration = 'underline';
            });
            link.addEventListener('mouseout', () => {
                link.style.textDecoration = 'none';
            });
        });
    </script>
</body>
</html>    """ 

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
