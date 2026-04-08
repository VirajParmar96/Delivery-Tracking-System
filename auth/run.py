import uvicorn

if __name__ =="__main__":
    uvicorn.run(
"app.main:app",# points to app instance inside app/main.py
        host="127.0.0.1",
        port=8001,
        reload=True# auto-reload in dev
    )