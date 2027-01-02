// it created this for itself.
function startComponents(spec) {
    const root = document.getElementById("root");
    const elements = new Map();
    const readouts = new Map();

    function createComponent(c) {
        let el = document.createElement("div");

        switch (c.type) {
            case "card":
            case "row":
            case "grid":
                el.className = `sm-${c.type}`;

                for (const child of c.children || []) {
                    el.appendChild(createComponent(child));
                }
                break;

            case "title":
            case "text":
                el.className = `sm-${c.type}`;
                el.textContent = c.text || "";
                break;

            case "metric":
                el.className = "sm-card";

                const label = document.createElement("div");
                label.className = "sm-label";
                label.textContent = c.label || "";

                const value = document.createElement("div");
                value.className = "sm-metric";
                value.textContent = c.value ?? 0;

                el.append(label, value);
                elements.set(c.id, value);

                return el;

            case "button":
                el = document.createElement("button");
                el.className = "sm-button";
                el.textContent = c.label || "Button";
                break;

            case "slider":
            case "number":
            case "input":
            case "checkbox":
            case "select": {
                const wrapper = document.createElement("label");
                wrapper.className = "sm-control";

                const label = document.createElement("span");
                label.textContent = c.label || c.id;

                wrapper.appendChild(label);

                if (c.type === "select") {
                    el = document.createElement("select");

                    for (const item of c.options || []) {
                        const option = document.createElement("option");
                        option.value = item;
                        option.textContent = item;
                        el.appendChild(option);
                    }
                } else {
                    el = document.createElement("input");

                    el.type = c.type === "slider"
                        ? "range"
                        : c.type === "input"
                            ? "text"
                            : c.type;

                    if (c.min !== undefined) el.min = c.min;
                    if (c.max !== undefined) el.max = c.max;
                    if (c.step !== undefined) el.step = c.step;
                }

                el.className = "sm-input";

                if (c.type === "checkbox") {
                    el.checked = Boolean(c.value);
                } else {
                    el.value = c.value ?? "";
                }

                if (c.type === "slider") {
                    el.className = "sm-slider";

                    const output = document.createElement("span");
                    output.textContent = el.value;

                    readouts.set(c.id, output);

                    el.addEventListener("input", () => {
                        output.textContent = el.value;
                    });

                    wrapper.appendChild(output);
                }

                wrapper.appendChild(el);
                elements.set(c.id, el);

                return wrapper;
            }

            case "progress":
                el = document.createElement("progress");
                el.max = c.max ?? 100;
                el.value = c.value ?? 0;
                break;

            case "canvas":
                el = document.createElement("canvas");
                el.className = "sm-canvas";
                el.width = c.width || 800;
                el.height = c.height || 400;
                break;

            case "panel":
                el.className = "sm-panel";
                break;

            default:
                throw new Error(`Unknown component: ${c.type}`);
        }

        if (c.id) elements.set(c.id, el);

        return el;
    }

    window.SM = {
        element(id) {
            return elements.get(id);
        },

        get(id) {
            const el = elements.get(id);

            if (el.type === "checkbox") return el.checked;

            if (el.type === "number" || el.type === "range") {
                return el.valueAsNumber;
            }

            return el.value;
        },

        set(id, value) {
            const el = elements.get(id);

            if (el.type === "checkbox") {
                el.checked = Boolean(value);
            } else if ("value" in el) {
                el.value = value;
            } else {
                el.textContent = value;
            }

            if (readouts.has(id)) {
                readouts.get(id).textContent = el.value;
            }
        },

        on(id, callback) {
            const el = elements.get(id);

            const event = el.tagName === "BUTTON"
                ? "click"
                : el.tagName === "SELECT"
                    ? "change"
                    : "input";

            el.addEventListener(event, callback);
        },

        canvas(id) {
            return elements.get(id);
        }
    };

    window.addEventListener("error", event => {
        const error = document.createElement("div");
        error.className = "sm-error";
        error.textContent = event.message;
        root.appendChild(error);
    });

    for (const component of spec.components) {
        root.appendChild(createComponent(component));
    }

    const script = document.createElement("script");
    script.textContent = spec.code || "";
    document.body.appendChild(script);
}

function renderComponents(spec) {
    const iframe = document.createElement("iframe");

    iframe.setAttribute("sandbox", "allow-scripts");
    iframe.referrerPolicy = "no-referrer";

    iframe.style.width = "100%";
    iframe.style.height = "200px";
    iframe.style.border = "none";
    iframe.style.borderRadius = "12px";

    const payload = JSON.stringify(spec)
        .replace(/</g, "\\u003c");

    window.addEventListener("message", event => {
        if (event.source !== iframe.contentWindow) return;

        if (event.data?.type === "SM_RESIZE") {
            const height = Number(event.data.height);
            if (Number.isFinite(height)) {
                iframe.style.height = Math.min(2000, Math.max(100, height)) + "px";
            }
        }
    })

    iframe.srcdoc = `
        <!DOCTYPE html> 
        <html>
        <head>
            <meta charset="UTF-8">

            <meta http-equiv="Content-Security-Policy"
                content="default-src 'none';
                script-src 'unsafe-inline';
                style-src 'unsafe-inline';
                img-src data: blob:;
                connect-src 'none';
                form-action 'none';
                base-uri 'none';
                frame-src 'none';
                object-src 'none';">

            <style>
                * {
                    box-sizing: border-box;
                }

                body {
                    margin: 0;
                    padding: 16px;
                    background: #171717;
                    color: #eeeeee;
                    font: 15px -apple-system, sans-serif;
                    line-height: 1.5;
                }

                #root {
                    display: flex;
                    flex-direction: column;
                    gap: 14px;
                }

                .sm-card {
                    background: #202020;
                    border: 1px solid #353535;
                    border-radius: 12px;
                    padding: 16px;
                }

                .sm-title {
                    font-size: 22px;
                    font-weight: 600;
                }

                .sm-text, .sm-label {
                    color: #bcbcbc;
                }

                .sm-row {
                    display: flex;
                    align-items: center;
                    gap: 12px;
                    flex-wrap: wrap;
                }

                .sm-grid {
                    display: grid;
                    grid-template-columns:
                        repeat(auto-fit, minmax(140px, 1fr));
                    gap: 12px;
                }

                .sm-metric {
                    font-size: 28px;
                    font-weight: 600;
                }

                .sm-button {
                    background: #eeeeee;
                    color: #171717;
                    border: 0;
                    padding: 10px 20px;
                    border-radius: 20px;
                    cursor: pointer;
                    font-weight: 600;
                }

                .sm-button:hover {
                    opacity: 0.85;
                }

                .sm-control {
                    display: flex;
                    flex-direction: column;
                    gap: 8px;
                }

                .sm-input {
                    background: #252525;
                    color: #eeeeee;
                    border: 1px solid #444;
                    border-radius: 10px;
                    padding: 10px;
                    min-width: 0;
                    max-width: 100%;
                }

                .sm-input[type="checkbox"] {
                    width: 20px;
                    height: 20px;
                }

                .sm-slider {
                    width: 100%;
                    accent-color: #a49bff;
                }

                .sm-canvas {
                    display: block;
                    width: 100%;
                    height: auto;
                    max-height: 360px;
                    object-fit: contain;
                    margin: 12px auto;
                    background: #101010;
                    border-radius: 12px;
                }

                progress {
                    width: 100%;
                    accent-color: #a49bff;
                }

                .sm-error {
                    color: #ff8080;
                    padding: 12px;
                }

                .sm-panel {
                    min-width: 0;
                }
            </style>
        </head>

        <body>
            <div id="root"></div>

            <script>
                (${startComponents.toString()})(${payload});

                function updateHeight() {
                    const root = document.getElementById("root");
                    const height = Math.ceil(
                        root.getBoundingClientRect().height
                    ) + 40;

                    window.parent.postMessage({
                        type: "SM_RESIZE",
                        height: height
                    }, "*");
                }

                const observer = new ResizeObserver(updateHeight);
                observer.observe(document.getElementById("root"));

                updateHeight();
            </script>
        </body>
        </html>
    `;

    return iframe;
}