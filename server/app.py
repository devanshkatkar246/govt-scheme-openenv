from fastapi import FastAPI
import subprocess
import threading

app = FastAPI()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/reset")
def reset():
    return {"status": "ok"}


def run_inference():
    subprocess.Popen(["python", "inference.py"])


def main():
    threading.Thread(target=run_inference, daemon=True).start()
    return app


if __name__ == "__main__":
    main()