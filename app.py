from flask import Flask, render_template
import psutil
import socket

app = Flask(__name__)


@app.route("/")
def home():
    hostname = socket.gethostname()

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent

    return render_template(
        "index.html",
        hostname=hostname,
        cpu=cpu,
        memory=memory,
        disk=disk
    )


if __name__ == "__main__":
    app.run(debug=True)