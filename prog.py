import math
import gradio as gr

# Custom styles for a premium glassmorphic dark-themed calculator
css = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;700&display=swap');

body, .gradio-container {
    font-family: 'Outfit', sans-serif !important;
    background: radial-gradient(circle at top right, #0f172a, #020617) !important;
    min-height: 100vh;
    padding-top: 20px;
}

/* Glassmorphic main container */
.calc-container {
    background: rgba(15, 23, 42, 0.4) !important;
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 28px !important;
    padding: 30px !important;
    box-shadow: 0 30px 60px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
    max-width: 850px;
    margin: 40px auto !important;
}

/* Header styling */
.calc-title {
    background: linear-gradient(135deg, #38bdf8, #818cf8, #c084fc) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    font-size: 2.5rem !important;
    font-weight: 800 !important;
    text-align: center;
    margin-bottom: 25px !important;
    letter-spacing: -0.03em;
}

/* Screen Display */
.calc-screen {
    background: rgba(2, 6, 23, 0.95) !important;
    border: 1px solid rgba(56, 189, 248, 0.3) !important;
    border-radius: 18px !important;
    box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.9), 0 0 20px rgba(56, 189, 248, 0.15) !important;
    padding: 14px 20px !important;
    margin-bottom: 20px !important;
}

.calc-screen textarea {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 2.2rem !important;
    color: #38bdf8 !important;
    background: transparent !important;
    border: none !important;
    text-align: right !important;
    resize: none !important;
    line-height: 1.2 !important;
    box-shadow: none !important;
    padding: 0 !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}

/* Custom buttons */
.calc-btn {
    border-radius: 14px !important;
    font-weight: 600 !important;
    font-size: 1.2rem !important;
    transition: all 0.15s ease !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2) !important;
    height: 58px !important;
    min-width: 0 !important;
}

.calc-btn:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 15px rgba(0, 0, 0, 0.3) !important;
}

.calc-btn:active {
    transform: translateY(1px) !important;
}

/* Number buttons */
.btn-num {
    background: rgba(30, 41, 59, 0.6) !important;
    color: #f1f5f9 !important;
}
.btn-num:hover {
    background: rgba(51, 65, 85, 0.8) !important;
    border-color: rgba(255, 255, 255, 0.15) !important;
}

/* Operator buttons */
.btn-op {
    background: rgba(30, 58, 138, 0.35) !important;
    color: #60a5fa !important;
    border-color: rgba(96, 165, 250, 0.25) !important;
}
.btn-op:hover {
    background: rgba(30, 58, 138, 0.6) !important;
    border-color: rgba(96, 165, 250, 0.45) !important;
    box-shadow: 0 0 12px rgba(96, 165, 250, 0.25) !important;
}

/* Scientific buttons */
.btn-sci {
    background: rgba(88, 28, 135, 0.3) !important;
    color: #c084fc !important;
    border-color: rgba(192, 132, 252, 0.2) !important;
}
.btn-sci:hover {
    background: rgba(88, 28, 135, 0.55) !important;
    border-color: rgba(192, 132, 252, 0.4) !important;
    box-shadow: 0 0 12px rgba(192, 132, 252, 0.25) !important;
}

/* Action buttons: Clear & Equal */
.btn-clear {
    background: rgba(153, 27, 27, 0.35) !important;
    color: #f87171 !important;
    border-color: rgba(248, 113, 113, 0.25) !important;
}
.btn-clear:hover {
    background: rgba(153, 27, 27, 0.6) !important;
    border-color: rgba(248, 113, 113, 0.45) !important;
    box-shadow: 0 0 12px rgba(248, 113, 113, 0.25) !important;
}

.btn-eq {
    background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    font-weight: 700 !important;
}
.btn-eq:hover {
    background: linear-gradient(135deg, #60a5fa, #a78bfa) !important;
    box-shadow: 0 0 20px rgba(99, 102, 241, 0.5) !important;
}

/* Tab styling and overrides */
.tabs {
    background: transparent !important;
    border: none !important;
}
.tab-nav {
    border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
    margin-bottom: 15px !important;
    display: flex !important;
    justify-content: flex-start !important;
    gap: 10px !important;
}
.tab-nav button {
    font-weight: 600 !important;
    color: #94a3b8 !important;
    background: transparent !important;
    border: none !important;
    padding: 8px 16px !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
}
.tab-nav button.selected {
    color: #38bdf8 !important;
    border-bottom-color: #38bdf8 !important;
}

/* History Column styling */
.history-pane {
    background: rgba(15, 23, 42, 0.3) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius: 20px !important;
    padding: 20px !important;
    height: 100% !important;
    display: flex;
    flex-direction: column;
}

.history-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 15px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    padding-bottom: 10px;
}

.history-title {
    font-weight: 600;
    color: #94a3b8;
    font-size: 1.1rem;
    margin: 0;
}

.btn-history-clear {
    font-size: 0.8rem !important;
    background: rgba(248, 113, 113, 0.1) !important;
    border: 1px solid rgba(248, 113, 113, 0.2) !important;
    color: #f87171 !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    cursor: pointer;
    transition: all 0.2s !important;
    font-weight: 500 !important;
}

.btn-history-clear:hover {
    background: rgba(248, 113, 113, 0.2) !important;
    transform: translateY(-1px) !important;
}
"""

def format_history(history):
    if not history:
        return "<p style='color: #6b7280; font-style: italic; text-align: center; margin-top: 40px;'>No calculations yet</p>"
    
    html = "<div style='max-height: 380px; overflow-y: auto; padding-right: 5px;'>"
    for expr, res in history[:20]:
        html += f"""
        <div style="background: rgba(255, 255, 255, 0.02); border: 1px solid rgba(255, 255, 255, 0.04); padding: 12px; border-radius: 10px; margin-bottom: 10px; font-family: 'JetBrains Mono', monospace;">
            <div style="color: #94a3b8; font-size: 0.85em; word-break: break-all; text-align: right;">{expr}</div>
            <div style="color: #38bdf8; font-size: 1.25em; font-weight: bold; text-align: right; margin-top: 6px; word-break: break-all;">= {res}</div>
        </div>
        """
    html += "</div>"
    return html

def handle_press(key, state_val):
    expr = state_val.get("expression", "")
    last_was_result = state_val.get("last_was_result", False)
    history = state_val.get("history", [])
    
    if key == "C":
        expr = ""
        last_was_result = False
    elif key == "⌫":
        deleted = False
        # Remove scientific function names completely on backspace
        for func in ["sin(", "cos(", "tan(", "log(", "sqrt("]:
            if expr.endswith(func):
                expr = expr[:-len(func)]
                deleted = True
                break
        if not deleted:
            if expr.endswith("ln("):
                expr = expr[:-3]
            elif expr:
                expr = expr[:-1]
        last_was_result = False
    elif key == "=":
        try:
            # Format expression for evaluation
            eval_expr = expr
            eval_expr = eval_expr.replace("π", "math.pi")
            eval_expr = eval_expr.replace("e", "math.e")
            eval_expr = eval_expr.replace("^", "**")
            
            # Safe globals dictionary
            safe_globals = {
                "math": math,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "ln": math.log,
                "sqrt": math.sqrt,
                "pi": math.pi,
                "e": math.e,
                "__builtins__": None
            }
            
            if eval_expr.strip() == "":
                result = ""
            else:
                # Safely evaluate
                res_val = eval(eval_expr, safe_globals, {})
                if isinstance(res_val, float):
                    if res_val.is_integer():
                        result = str(int(res_val))
                    else:
                        # Clean representation up to 8 decimal places
                        result = f"{res_val:.8f}".rstrip('0').rstrip('.')
                else:
                    result = str(res_val)
                
                # Update history
                history.insert(0, (expr, result))
                
            expr = result
            last_was_result = True
            state_val["expression"] = expr
            state_val["last_was_result"] = last_was_result
            state_val["history"] = history
            return expr if expr else "0", state_val, format_history(history)
            
        except Exception:
            # Let the user modify their incorrect expression
            state_val["last_was_result"] = False
            return "Error (Press C to clear)", state_val, format_history(history)
            
    elif key in ["sin", "cos", "tan", "log", "sqrt"]:
        if last_was_result:
            expr = key + "("
            last_was_result = False
        else:
            expr += key + "("
    elif key == "ln":
        if last_was_result:
            expr = "ln("
            last_was_result = False
        else:
            expr += "ln("
    else:
        # Standard input: digits, operators, decimal, parentheses
        if last_was_result:
            if key in ["+", "-", "*", "/", "^"]:
                expr = expr + key
            else:
                expr = key
            last_was_result = False
        else:
            expr += key
            
    state_val["expression"] = expr
    state_val["last_was_result"] = last_was_result
    state_val["history"] = history
    
    return expr if expr else "0", state_val, format_history(history)

def clear_history(state_val):
    state_val["history"] = []
    expr = state_val.get("expression", "")
    return expr if expr else "0", state_val, format_history([])

# Build layout
with gr.Blocks(title="NexusCalc") as demo:
    # State holds expression, flag for result display, and history list
    state = gr.State({"expression": "", "last_was_result": False, "history": []})
    
    with gr.Column(elem_classes=["calc-container"]):
        gr.HTML("<h1 class='calc-title'>NexusCalc</h1>")
        
        with gr.Row():
            # Left: Display and Keypad
            with gr.Column(scale=3):
                # Textbox is formatted read-only screen
                display = gr.Textbox(
                    value="0",
                    interactive=False,
                    show_label=False,
                    container=False,
                    elem_classes=["calc-screen"]
                )
                
                # We need to forward-declare history_html so we can refer to it in button click handlers
                # but wait! Since history_html is defined in the right column, we can either define it before the keypad,
                # or define it as None and assign it later, or just define the right column first but that changes the visual order.
                # Actually, in Gradio, we can define the layout structure first, then define the event handlers afterwards!
                # That is a standard and recommended practice in Gradio: define all layout components, and then bind events.
                # This completely solves any variable referencing order issues!
                
                with gr.Tabs(elem_classes=["tabs"]):
                    with gr.Tab("Standard", id=0):
                        grid_layout = [
                            ["C", "⌫", "(", ")"],
                            ["7", "8", "9", "/"],
                            ["4", "5", "6", "*"],
                            ["1", "2", "3", "-"],
                            ["0", ".", "=", "+"]
                        ]
                        
                        standard_buttons = {}
                        for row in grid_layout:
                            with gr.Row():
                                for key in row:
                                    if key in ["C", "⌫"]:
                                        cls = "btn-clear"
                                    elif key == "=":
                                        cls = "btn-eq"
                                    elif key in ["/", "*", "-", "+"]:
                                        cls = "btn-op"
                                    else:
                                        cls = "btn-num"
                                    standard_buttons[key] = gr.Button(key, elem_classes=["calc-btn", cls])
                                    
                    with gr.Tab("Scientific", id=1):
                        sci_layout = [
                            ["sin", "cos", "tan"],
                            ["log", "ln", "sqrt"],
                            ["^", "π", "e"]
                        ]
                        
                        scientific_buttons = {}
                        for row in sci_layout:
                            with gr.Row():
                                for key in row:
                                    scientific_buttons[key] = gr.Button(key, elem_classes=["calc-btn", "btn-sci"])
            
            # Right: Dynamic History Pane
            with gr.Column(scale=2, elem_classes=["history-pane"]):
                with gr.Row(elem_classes=["history-header"]):
                    gr.HTML("<h3 class='history-title'>History Log</h3>")
                    btn_clear_hist = gr.Button("Clear", elem_classes=["btn-history-clear"])
                
                # HTML output for calculations history
                history_html = gr.HTML(format_history([]))

    # Now bind all event handlers since all components are fully initialized
    for key, btn in standard_buttons.items():
        btn.click(
            fn=lambda val, k=key: handle_press(k, val),
            inputs=[state],
            outputs=[display, state, history_html]
        )
        
    for key, btn in scientific_buttons.items():
        btn.click(
            fn=lambda val, k=key: handle_press(k, val),
            inputs=[state],
            outputs=[display, state, history_html]
        )
        
    btn_clear_hist.click(
        fn=clear_history,
        inputs=[state],
        outputs=[display, state, history_html]
    )

if __name__ == "__main__":
    # Launch on local server
    demo.launch(server_name="127.0.0.1", server_port=7860, css=css, theme=gr.themes.Default(), share=False)
#asdfjnadfn
#sdkjnf]
