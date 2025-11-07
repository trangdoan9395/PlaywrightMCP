def perform_action(page, action, locator=None, value=None):
    if action == "goto":
        page.goto(locator)
    elif action == "fill":
        page.fill(locator, value)
    elif action == "click":
        page.click(locator)
    elif action == "wait":
        page.wait_for_timeout(int(value))
    else:
        raise ValueError(f"Unsupported action: {action}")