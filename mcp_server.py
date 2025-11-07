from fastapi import FastAPI
from action.browser import run_playwright_action
import uvicorn

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Playwright MCP Server is running 🚀"}

@app.post("/run")
def run_action(action: str, selector: str = None, text: str = None, url: str = None):
    """
    Endpoint để gọi hành động Playwright.
    Ví dụ:
      POST /run?action=click&selector=#login-button
      POST /run?action=type&selector=#username&text=admin
    """
    result = run_playwright_action(action, selector, text, url)
    return result


if __name__ == "__main__":
    uvicorn.run("mcp_server:app", host="127.0.0.1", port=8000, reload=True)