import os
import sys
import webbrowser
import threading
import time

def open_browser():
    time.sleep(1.5)
    print("Opening browser to http://127.0.0.1:8000 ...")
    webbrowser.open("http://127.0.0.1:8000")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, "rice_model.pth")

    if not os.path.exists(model_path):
        print("Model weights not found. Running training on dataset...")
        import train_pytorch_model
        train_pytorch_model.main()

    import uvicorn
    from app import app

    threading.Thread(target=open_browser, daemon=True).start()
    uvicorn.run(app, host="127.0.0.1", port=8000)

if __name__ == "__main__":
    main()
