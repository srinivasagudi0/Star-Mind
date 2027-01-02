// it created this for itself.
function startComponents(spec) {
    const root = document.getElementById("root");
    const elements = new Map();
    const readouts = new Map();
    const canvasViews = new Map();
    let errorElement = null;

    function reportError(error) {
        const message = error?.message || String(error);
        const errorText = `Interactive error: ${message}`;

        if (errorElement?.textContent === errorText) return;

        if (!errorElement) {
            errorElement = document.createElement("div");
            errorElement.className = "sm-error";
            root.appendChild(errorElement);
        }

        errorElement.textContent = errorText;
        console.error("Star Mind interactive error:", error);
    }

    function getValue(el) {
        if (el.type === "checkbox") return el.checked;

        if (el.type === "number" || el.type === "range") {
            return el.valueAsNumber;
        }

        if ("value" in el) return el.value;

        return el.textContent;
    }

    function getEventName(el) {
        if (el.tagName === "BUTTON") return "click";
        if (el.tagName === "SELECT") return "change";
        return "input";
    }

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
                el.type = "button";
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

                for (const child of c.children || []) {
                    el.appendChild(createComponent(child));
                }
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

            if (!el) throw new Error(`Unknown component id: ${id}`);

            return getValue(el);
        },

        set(id, value) {
            const el = elements.get(id);

            if (!el) throw new Error(`Unknown component id: ${id}`);

            const oldValue = getValue(el);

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

            if ((el instanceof HTMLInputElement || el instanceof HTMLSelectElement) &&
                oldValue !== getValue(el)) {
                el.dispatchEvent(new Event(getEventName(el)));
            }
        },

        on(id, callback) {
            const el = elements.get(id);

            if (!el) throw new Error(`Unknown component id: ${id}`);

            const event = getEventName(el);

            el.addEventListener(event, eventObject => {
                callback(el.tagName === "BUTTON" ? eventObject : getValue(el), eventObject);
            });
        },

        canvas(id) {
            const canvas = elements.get(id);

            if (!canvas) throw new Error(`Unknown canvas id: ${id}`);

            if (!canvasViews.has(canvas)) {
                const context = canvas.getContext("2d");
                const view = new Proxy(canvas, {
                    get(target, property) {
                        if (property in target) {
                            const value = target[property];
                            return typeof value === "function"
                                ? value.bind(target)
                                : value;
                        }

                        const value = context[property];
                        return typeof value === "function"
                            ? value.bind(context)
                            : value;
                    },

                    set(target, property, value) {
                        if (property in target) target[property] = value;
                        else context[property] = value;
                        return true;
                    }
                });

                canvasViews.set(canvas, view);
            }

            return canvasViews.get(canvas);
        }
    };

    window.reportSMError = reportError;

    window.addEventListener("error", event => {
        reportError(event.error || event.message);
    });

    window.addEventListener("unhandledrejection", event => {
        reportError(event.reason);
    });

    for (const component of spec.components) {
        root.appendChild(createComponent(component));
    }

    const script = document.createElement("script");
    script.textContent = `try {
${spec.code || ""}
} catch (error) {
    window.reportSMError(error);
}`;
    document.body.appendChild(script);
}

const interactiveFrames = new Map();

window.addEventListener("message", event => {
    for (const [iframe] of interactiveFrames) {
        if (!iframe.isConnected) {
            interactiveFrames.delete(iframe);
            continue;
        }

        if (event.source !== iframe.contentWindow) continue;

        if (event.data?.type === "SM_RESIZE") {
            const height = Number(event.data.height);

            if (Number.isFinite(height)) {
                iframe.style.height = Math.max(1, Math.ceil(height)) + "px";
            }
        }
    }
});

function renderComponents(spec) {
    const iframe = document.createElement("iframe");

    iframe.setAttribute("sandbox", "allow-scripts");
    iframe.setAttribute("scrolling", "no");
    iframe.referrerPolicy = "no-referrer";

    iframe.style.width = "100%";
    iframe.style.height = "1px";
    iframe.style.border = "none";
    iframe.style.borderRadius = "12px";
    iframe.style.display = "block";
    iframe.style.overflow = "hidden";

    const payload = JSON.stringify(spec)
        .replace(/</g, "\\u003c");

    interactiveFrames.set(iframe, true);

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
                    padding: 12px;
                    overflow: hidden;
                    background: #131625;
                    color: #f3f4f8;
                    font: 14px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                    line-height: 1.45;
                }

                #root {
                    display: flex;
                    flex-direction: column;
                    gap: 10px;
                    min-width: 0;
                }

                .sm-card {
                    background: #1d2235;
                    border: 1px solid #323954;
                    border-radius: 10px;
                    padding: 12px;
                }

                .sm-title {
                    color: #ffffff;
                    font-size: 19px;
                    font-weight: 700;
                }

                .sm-text, .sm-label {
                    color: #aeb6d2;
                }

                .sm-row {
                    display: flex;
                    align-items: flex-end;
                    gap: 10px;
                    flex-wrap: wrap;
                }

                .sm-grid {
                    display: grid;
                    grid-template-columns:
                        repeat(auto-fit, minmax(170px, 1fr));
                    gap: 10px;
                }

                .sm-metric {
                    color: #ffffff;
                    font-size: 25px;
                    font-weight: 700;
                    overflow-wrap: anywhere;
                }

                .sm-button {
                    background: #8e7dff;
                    color: #111322;
                    border: 0;
                    padding: 9px 16px;
                    border-radius: 8px;
                    cursor: pointer;
                    font-weight: 600;
                }

                .sm-button:hover {
                    opacity: 0.85;
                }

                .sm-control {
                    display: flex;
                    flex-direction: column;
                    gap: 6px;
                    min-width: 0;
                }

                .sm-input {
                    width: 100%;
                    background: #171b2b;
                    color: #f3f4f8;
                    border: 1px solid #3b4463;
                    border-radius: 8px;
                    padding: 8px 10px;
                    min-width: 0;
                    max-width: 100%;
                }

                .sm-input[type="checkbox"] {
                    width: 20px;
                    height: 20px;
                }

                .sm-slider {
                    width: 100%;
                    padding: 0;
                    accent-color: #a99cff;
                }

                .sm-canvas {
                    display: block;
                    width: min(100%, 800px);
                    height: auto;
                    margin: 2px auto;
                    background: #0d1120;
                    border: 1px solid #303957;
                    border-radius: 10px;
                }

                progress {
                    width: 100%;
                    accent-color: #a99cff;
                }

                .sm-error {
                    color: #ffb4b4;
                    background: #3a202a;
                    border: 1px solid #6d3441;
                    border-radius: 8px;
                    padding: 9px 10px;
                    overflow-wrap: anywhere;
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
                    const height = Math.ceil(document.body.scrollHeight);

                    window.parent.postMessage({
                        type: "SM_RESIZE",
                        height: height
                    }, "*");
                }

                if (window.ResizeObserver) {
                    const observer = new ResizeObserver(updateHeight);
                    observer.observe(document.getElementById("root"));
                }

                updateHeight();
            </script>
        </body>
        </html>
    `;

    return iframe;
}
