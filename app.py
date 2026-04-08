from fastapi import FastAPI
import threading
import time
import subprocess

app = FastAPI()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/reset")
def reset():
    return {"status": "ok"}


def run_inference():
    subprocess.Popen(["python", "inference.py"])


# run inference once in background
threading.Thread(target=run_inference, daemon=True).start()