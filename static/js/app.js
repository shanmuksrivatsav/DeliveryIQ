
// ==========================================
// DELIVERYIQ — WORKSPACE CONTROLLER
// ==========================================

const COLORS = {
    blue: "#4263eb",
    green: "#159a80",
    red: "#d65a58",
    orange: "#e5a24e",
    purple: "#8964cc",
    gray: "#a3a3a3"
};

const PALETTE = [
    "#4263eb",
    "#159a80",
    "#e5a24e",
    "#d65a58",
    "#8964cc"
];

const numberFormat = new Intl.NumberFormat("en-IN");

let isBusy = false;
let currentView = "workspace";
let resizeTimer;

const welcomeHTML =
    document.getElementById("chat-messages").innerHTML;


// ==========================================
// API UTILITIES
// ==========================================

async function api(url, options = {}) {

    const response = await fetch(url, options);
    const data = await response.json();

    if (!response.ok || data.status === "error") {
        throw new Error(
            data.message || data.answer || "Request failed."
        );
    }

    return data;
}

function formatNumber(value) {
    return numberFormat.format(value);
}

function formatDecimal(value) {
    return Number(value).toFixed(2);
}

function createElement(tag, className, text) {

    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    if (text !== undefined) {
        element.textContent = text;
    }

    return element;
}


// ==========================================
// WORKSPACE VIEW MANAGEMENT
// ==========================================

function setView(view) {

    if (!["workspace", "dashboard", "assistant"].includes(view)) {
        return;
    }

    currentView = view;

    document.getElementById("workspace").dataset.view = view;

    document.querySelectorAll(".view-button").forEach(button => {

        const active = button.dataset.view === view;

        button.classList.toggle("active", active);

        button.setAttribute("aria-pressed", String(active));
    });

    scheduleChartResize();
}

function togglePanel(panel) {

    if (currentView === panel) {
        setView("workspace");
    } else {
        setView(panel);
    }
}

function scheduleChartResize() {

    clearTimeout(resizeTimer);

    resizeTimer = setTimeout(() => {

        document.querySelectorAll(".js-plotly-plot").forEach(chart => {

            if (chart.offsetWidth > 0 && chart.offsetHeight > 0) {

                Plotly.Plots.resize(chart).catch(() => {});
            }
        });

    }, 150);
}

window.addEventListener("resize", scheduleChartResize);


// ==========================================
// CHART CONFIGURATION
// ==========================================

const plotConfig = {
    responsive: true,
    displayModeBar: false,
    displaylogo: false
};

function chartLayout(extra = {}) {

    return {
        autosize: true,

        paper_bgcolor: "rgba(0,0,0,0)",
        plot_bgcolor: "rgba(0,0,0,0)",

        font: {
            family: "Arial, sans-serif",
            size: 11,
            color: "#666666"
        },

        margin: {
            l: 50,
            r: 20,
            t: 20,
            b: 65
        },

        xaxis: {
            automargin: true,
            showgrid: false,
            zeroline: false,
            tickfont: { size: 10 }
        },

        yaxis: {
            automargin: true,
            gridcolor: "#e9e9e9",
            zeroline: false,
            rangemode: "tozero"
        },

        legend: {
            orientation: "h",
            x: 0,
            y: -0.25,
            font: { size: 10 }
        },

        hoverlabel: {
            bgcolor: "#171717",
            bordercolor: "#171717",
            font: {
                color: "#ffffff",
                size: 12
            }
        },

        ...extra
    };
}

function barChart(id, labels, values, colors, yLabel) {

    return Plotly.newPlot(id, [

        {
            x: labels,
            y: values,
            type: "bar",

            marker: {
                color: colors
            },

            hovertemplate:
                "%{x}<br>%{y:.2f}<extra></extra>"
        }

    ], chartLayout({

        bargap: 0.35,

        yaxis: {
            title: {
                text: yLabel,
                font: { size: 10 }
            },
            gridcolor: "#e9e9e9",
            rangemode: "tozero",
            automargin: true
        }

    }), plotConfig);
}

function pieChart(id, labels, values, colors) {

    return Plotly.newPlot(id, [

        {
            labels: labels,
            values: values,
            type: "pie",
            hole: 0.58,

            marker: {
                colors: colors,
                line: {
                    color: "#ffffff",
                    width: 2
                }
            },

            textinfo: "percent",
            textposition: "inside",
            sort: false,

            hovertemplate:
                "%{label}<br>%{value:,}<br>%{percent}<extra></extra>"
        }

    ], chartLayout({

        margin: {
            l: 15,
            r: 15,
            t: 10,
            b: 35
        },

        legend: {
            orientation: "h",
            x: 0.5,
            xanchor: "center",
            y: -0.1,
            font: { size: 10 }
        }

    }), plotConfig);
}


// ==========================================
// DASHBOARD — KPI METRICS
// ==========================================

function renderKPIs(kpis) {

    const container = document.getElementById("kpi-grid");

    const metrics = [

        {
            label: "Total orders",
            value: formatNumber(kpis.total_orders),
            note: "Across all operational cities"
        },

        {
            label: "Delivered orders",
            value: formatNumber(kpis.delivered_orders),
            note: `${formatDecimal(kpis.completion_rate)}% completion rate`
        },

        {
            label: "Cancelled orders",
            value: formatNumber(kpis.cancelled_orders),
            note: "Total unsuccessful orders"
        },

        {
            label: "Cancellation rate",
            value: `${formatDecimal(kpis.cancellation_rate)}%`,
            note: "Policy target: ≤ 10%"
        },

        {
            label: "Average delivery time",
            value: `${formatDecimal(kpis.avg_delivery_time)} min`,
            note: "Delivery SLA: 40 minutes"
        },

        {
            label: "SLA breach rate",
            value: `${formatDecimal(kpis.sla_breach_rate)}%`,
            note: "Policy target: ≤ 15%"
        },

        {
            label: "Customer rating",
            value: `${formatDecimal(kpis.avg_rating)} / 5`,
            note: `${formatNumber(kpis.total_reviews)} submitted reviews`
        },

        {
            label: "Operational cities",
            value: formatNumber(kpis.total_cities),
            note: "India operations"
        }
    ];

    container.replaceChildren();

    metrics.forEach(metric => {

        const item = createElement("div", "kpi-item");

        item.appendChild(
            createElement("div", "kpi-label", metric.label)
        );

        item.appendChild(
            createElement("div", "kpi-value", metric.value)
        );

        item.appendChild(
            createElement("div", "kpi-note", metric.note)
        );

        container.appendChild(item);
    });
}


// ==========================================
// DASHBOARD — ALL SEVEN CHARTS
// ==========================================

async function renderDashboardCharts(data) {

    const cities = data.city_performance;

    const cityNames = cities.map(row => row.city);

    const monthly = data.monthly_trends;

    const reasons = data.cancellation_reasons;

    const categories = data.delivery_categories;

    const feedback = data.feedback_distribution;

    const peak = data.peak_performance;

    const categoryColors = {
        Fast: COLORS.green,
        Standard: COLORS.blue,
        Delayed: COLORS.red
    };

    const feedbackColors = {
        Positive: COLORS.green,
        Neutral: COLORS.orange,
        Negative: COLORS.red
    };

    const charts = [

        // 1. Monthly order trends

        Plotly.newPlot("monthly-chart", [

            {
                x: monthly.map(row => row.month),
                y: monthly.map(row => row.total_orders),
                name: "Total orders",
                type: "scatter",
                mode: "lines+markers",
                line: {
                    color: COLORS.blue,
                    width: 2.5
                },
                marker: { size: 5 }
            },

            {
                x: monthly.map(row => row.month),
                y: monthly.map(row => row.delivered_orders),
                name: "Delivered",
                type: "scatter",
                mode: "lines+markers",
                line: {
                    color: COLORS.green,
                    width: 2
                },
                marker: { size: 4 }
            },

            {
                x: monthly.map(row => row.month),
                y: monthly.map(row => row.cancelled_orders),
                name: "Cancelled",
                type: "scatter",
                mode: "lines+markers",
                line: {
                    color: COLORS.red,
                    width: 2
                },
                marker: { size: 4 }
            }

        ], chartLayout({

            hovermode: "x unified",

            margin: {
                l: 55,
                r: 15,
                t: 15,
                b: 85
            }

        }), plotConfig),


        // 2. City cancellation rate

        barChart(
            "cancellation-chart",
            cityNames,
            cities.map(row => row.cancellation_rate),
            cities.map(row =>
                row.cancellation_rate > 10
                    ? COLORS.red
                    : COLORS.green
            ),
            "Cancellation (%)"
        ),


        // 3. Average delivery time

        barChart(
            "delivery-chart",
            cityNames,
            cities.map(row => row.avg_delivery_time),
            cities.map(row =>
                row.avg_delivery_time > 40
                    ? COLORS.orange
                    : COLORS.green
            ),
            "Minutes"
        ),


        // 4. Cancellation reasons

        pieChart(
            "reason-chart",
            reasons.map(row => row.cancellation_reason),
            reasons.map(row => row.cancellation_count),
            PALETTE
        ),


        // 5. Delivery categories

        pieChart(
            "category-chart",
            categories.map(row => row.delivery_category),
            categories.map(row => row.delivery_count),
            categories.map(row =>
                categoryColors[row.delivery_category]
                || COLORS.gray
            )
        ),


        // 6. Customer feedback

        barChart(
            "feedback-chart",
            feedback.map(row => row.feedback_category),
            feedback.map(row => row.feedback_count),
            feedback.map(row =>
                feedbackColors[row.feedback_category]
                || COLORS.gray
            ),
            "Reviews"
        ),


        // 7. Peak-hour performance

        Plotly.newPlot("peak-chart", [

            {
                x: peak.map(row => row.peak_period),
                y: peak.map(row => row.avg_delivery_time),
                name: "Delivery time",
                type: "bar",
                marker: {
                    color: COLORS.blue
                }
            },

            {
                x: peak.map(row => row.peak_period),
                y: peak.map(row => row.avg_assignment_time),
                name: "Assignment time",
                type: "bar",
                marker: {
                    color: COLORS.orange
                }
            }

        ], chartLayout({

            barmode: "group",

            yaxis: {
                title: { text: "Minutes" },
                gridcolor: "#e9e9e9",
                rangemode: "tozero",
                automargin: true
            }

        }), plotConfig)
    ];

    await Promise.all(charts);
}


// ==========================================
// DASHBOARD — CITY PERFORMANCE TABLE
// ==========================================

function renderCityTable(cities) {

    const tbody = document.querySelector("#city-table tbody");

    tbody.replaceChildren();

    cities.forEach(city => {

        const row = document.createElement("tr");

        const values = [
            city.city,
            formatNumber(city.total_orders),
            formatNumber(city.delivered_orders),
            formatNumber(city.cancelled_orders),
            `${formatDecimal(city.cancellation_rate)}%`,
            `${formatDecimal(city.avg_delivery_time)} min`,
            `${formatDecimal(city.sla_breach_rate)}%`
        ];

        values.forEach(value => {

            const cell = document.createElement("td");

            cell.textContent = value;

            row.appendChild(cell);
        });

        tbody.appendChild(row);
    });
}


// ==========================================
// LOAD DASHBOARD
// ==========================================

async function loadDashboard() {

    const errorBox = document.getElementById("dashboard-error");

    errorBox.hidden = true;

    try {

        const response = await api("/api/dashboard");

        const data = response.data;

        renderKPIs(data.kpis);

        renderCityTable(data.city_performance);

        await renderDashboardCharts(data);

        scheduleChartResize();

    } catch (error) {

        errorBox.textContent =
            "Unable to load dashboard: " + error.message;

        errorBox.hidden = false;

        console.error(error);
    }
}


// ==========================================
// SAFE MARKDOWN RENDERING
// ==========================================

function escapeHTML(value) {

    return String(value ?? "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
}

function inlineMarkdown(value) {

    return escapeHTML(value)
        .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
        .replace(/`([^`]+)`/g, "<code>$1</code>");
}

function tableCells(line) {

    return line.trim()
        .replace(/^\|/, "")
        .replace(/\|$/, "")
        .split("|")
        .map(cell => cell.trim());
}

function renderMarkdown(text) {

    const lines = String(text ?? "").split("\n");

    let html = "";
    let listType = null;

    function closeList() {

        if (listType) {
            html += `</${listType}>`;
            listType = null;
        }
    }

    for (let i = 0; i < lines.length; i++) {

        const line = lines[i].trim();

        if (!line) {

            closeList();
            continue;
        }

        // Fenced code blocks

        if (line.startsWith("```")) {

            closeList();

            const code = [];

            i++;

            while (
                i < lines.length &&
                !lines[i].trim().startsWith("```")
            ) {
                code.push(lines[i]);
                i++;
            }

            html += `<pre>${escapeHTML(code.join("\n"))}</pre>`;

            continue;
        }

        // Markdown tables

        if (
            line.startsWith("|") &&
            i + 1 < lines.length &&
            /^\s*\|?[\s:|-]+\|?\s*$/.test(lines[i + 1]) &&
            lines[i + 1].includes("---")
        ) {

            closeList();

            const headers = tableCells(line);

            html += '<div class="table-wrapper"><table><thead><tr>';

            headers.forEach(header => {
                html += `<th>${inlineMarkdown(header)}</th>`;
            });

            html += "</tr></thead><tbody>";

            i += 2;

            while (
                i < lines.length &&
                lines[i].trim().startsWith("|")
            ) {

                html += "<tr>";

                tableCells(lines[i]).forEach(cell => {
                    html += `<td>${inlineMarkdown(cell)}</td>`;
                });

                html += "</tr>";

                i++;
            }

            html += "</tbody></table></div>";

            i--;

            continue;
        }

        // Headings

        const heading = line.match(/^(#{1,6})\s+(.+)$/);

        if (heading) {

            closeList();

            const level = Math.min(heading[1].length + 1, 4);

            html +=
                `<h${level}>${inlineMarkdown(heading[2])}</h${level}>`;

            continue;
        }

        // Horizontal rules

        if (/^[-*_]{3,}$/.test(line)) {

            closeList();

            html += "<hr>";

            continue;
        }

        // Unordered and ordered lists

        const bullet = line.match(/^[-*•]\s+(.+)$/);
        const ordered = line.match(/^\d+\.\s+(.+)$/);

        if (bullet || ordered) {

            const type = bullet ? "ul" : "ol";

            if (listType !== type) {

                closeList();

                listType = type;

                html += `<${type}>`;
            }

            html += `<li>${inlineMarkdown(
                bullet ? bullet[1] : ordered[1]
            )}</li>`;

            continue;
        }

        closeList();

        html += `<p>${inlineMarkdown(line)}</p>`;
    }

    closeList();

    return html;
}


// ==========================================
// CHAT MESSAGE MANAGEMENT
// ==========================================

function scrollChat() {

    const container = document.getElementById("chat-messages");

    requestAnimationFrame(() => {
        container.scrollTop = container.scrollHeight;
    });
}

function removeWelcome() {

    document.getElementById("welcome-screen")?.remove();
}

function addMessage(role, text) {

    removeWelcome();

    const container = document.getElementById("chat-messages");

    const message = createElement(
        "div",
        `message ${role}`
    );

    const label = createElement(
        "div",
        "message-label",
        role === "user" ? "You" : "DeliveryIQ"
    );

    const content = createElement("div", "message-content");

    if (role === "user") {

        content.textContent = text;

    } else {

        content.innerHTML = renderMarkdown(text);
    }

    message.appendChild(label);
    message.appendChild(content);

    container.appendChild(message);

    scrollChat();

    return message;
}

function addLoadingMessage() {

    const message = addMessage("assistant", "");

    const content = message.querySelector(".message-content");

    const loading = createElement("div", "loading-message");

    loading.textContent = "Analyzing your request...";

    const dots = createElement("div", "typing-dots");

    for (let i = 0; i < 3; i++) {
        dots.appendChild(document.createElement("span"));
    }

    content.appendChild(loading);
    content.appendChild(dots);

    scrollChat();

    return message;
}


// ==========================================
// CHAT — EVIDENCE AND SOURCES
// ==========================================

function addEvidence(message, response) {

    const tools = response.tools_used || [];

    if (tools.length) {

        const tags = createElement("div", "tool-tags");

        const toolNames = {
            sql: "SQL analysis",
            rag: "Policy retrieval",
            analytics: "Python analytics"
        };

        tools.forEach(tool => {

            tags.appendChild(

                createElement(
                    "span",
                    "tool-tag",
                    toolNames[tool] || tool
                )
            );
        });

        message.appendChild(tags);
    }

    const sources = response.sources || [];
    const queries = response.sql_queries || [];

    const resolved =
        response.resolved_question &&
        response.resolved_question !== response.question;

    if (!sources.length && !queries.length && !resolved) {
        return;
    }

    const evidence = createElement("div", "evidence-details");

    const details = document.createElement("details");

    details.appendChild(

        createElement(
            "summary",
            "",
            "View supporting evidence"
        )
    );

    if (resolved) {

        details.appendChild(

            createElement(
                "p",
                "resolved-question",
                "Interpreted question: " + response.resolved_question
            )
        );
    }

    if (sources.length) {

        details.appendChild(
            createElement("strong", "", "Policy sources")
        );

        const list = document.createElement("ul");

        sources.forEach(source => {

            let label;

            if (typeof source === "string") {

                label = source;

            } else {

                label =
                    `${source.source || "Document"} — Page ${source.page || "?"}`;
            }

            list.appendChild(
                createElement("li", "", label)
            );
        });

        details.appendChild(list);
    }

    if (queries.length) {

        details.appendChild(
            createElement("strong", "", "Executed SQL")
        );

        queries.forEach(query => {

            details.appendChild(
                createElement("pre", "sql-query", query)
            );
        });
    }

    evidence.appendChild(details);

    message.appendChild(evidence);
}


// ==========================================
// CHAT — EMBEDDED CHARTS
// ==========================================

async function renderChatChart(message, chart) {

    const container = createElement("div", "chat-chart");

    message.appendChild(container);

    const layout = chartLayout({

        title: {
            text: escapeHTML(chart.title || "Supporting analysis"),
            font: {
                size: 12,
                color: "#222222"
            },
            x: 0.05,
            xanchor: "left"
        },

        margin: {
            l: 50,
            r: 20,
            t: 50,
            b: 75
        }
    });

    if (chart.type === "pie") {

        await Plotly.newPlot(container, [

            {
                labels: chart.labels.map(escapeHTML),
                values: chart.values,
                type: "pie",
                hole: 0.45,

                marker: {
                    colors: PALETTE
                },

                textinfo: "percent",

                hovertemplate:
                    "%{label}<br>%{value:,}<br>%{percent}<extra></extra>"
            }

        ], layout, plotConfig);

    } else {

        const traces = (chart.series || []).map((series, index) => {

            const color = PALETTE[index % PALETTE.length];

            const trace = {
                x: chart.x.map(escapeHTML),
                y: series.values,
                name: escapeHTML(series.name),
                marker: { color: color }
            };

            if (chart.type === "line") {

                trace.type = "scatter";
                trace.mode = "lines+markers";

                trace.line = {
                    color: color,
                    width: 2.5
                };

            } else {

                trace.type = "bar";
            }

            return trace;
        });

        layout.barmode = "group";

        layout.yaxis = {
            title: {
                text: escapeHTML(chart.y_label || "")
            },
            gridcolor: "#e9e9e9",
            automargin: true,
            rangemode: "tozero"
        };

        await Plotly.newPlot(
            container,
            traces,
            layout,
            plotConfig
        );
    }

    scheduleChartResize();
    scrollChat();
}


// ==========================================
// CONVERSATION STATUS
// ==========================================

function updateMemoryStatus(turns) {

    document.getElementById("memory-status").textContent =
        `Context: ${turns || 0}/20 turns`;
}

function setBusy(busy) {

    isBusy = busy;

    document.getElementById("send-btn").disabled = busy;

    document.getElementById("reset-btn").disabled = busy;

    document.getElementById("question-input").disabled = busy;
}


// ==========================================
// SEND CHAT QUESTION
// ==========================================

async function sendQuestion(question) {

    question = String(question || "").trim();

    if (!question || isBusy) {
        return;
    }

    if (question.length > 2000) {
        return;
    }

    // Preserve split mode while chatting.

    if (currentView === "dashboard") {
        setView("assistant");
    }

    setBusy(true);

    document.getElementById("question-input").value = "";

    addMessage("user", question);

    const loading = addLoadingMessage();

    try {

        const response = await api("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })
        });

        loading.remove();

        const message = addMessage(
            "assistant",
            response.answer || "No response was returned."
        );

        for (const chart of response.charts || []) {

            try {

                await renderChatChart(message, chart);

            } catch (chartError) {

                console.error("Chart rendering failed:", chartError);

                message.appendChild(

                    createElement(
                        "p",
                        "resolved-question",
                        "Supporting chart could not be displayed."
                    )
                );
            }
        }

        addEvidence(message, response);

        updateMemoryStatus(response.memory_turns);

    } catch (error) {

        loading.remove();

        addMessage(
            "assistant",
            "Unable to complete the request. " +
            error.message +
            " Please try again."
        );

    } finally {

        setBusy(false);

        if (currentView !== "dashboard") {

            document.getElementById("question-input").focus();
        }

        scrollChat();
    }
}


// ==========================================
// RESET AND RESTORE CONVERSATION
// ==========================================

function welcomeMessage() {

    const container = document.getElementById("chat-messages");

    container.querySelectorAll(".js-plotly-plot").forEach(chart => {
        Plotly.purge(chart);
    });

    container.innerHTML = welcomeHTML;

    container.scrollTop = 0;
}

async function resetChat() {

    if (isBusy) {
        return;
    }

    setBusy(true);

    try {

        await api("/api/reset", {
            method: "POST"
        });

        welcomeMessage();

        updateMemoryStatus(0);

        document.getElementById("question-input").value = "";

    } catch (error) {

        addMessage(
            "assistant",
            "Unable to reset conversation. Please try again."
        );

    } finally {

        setBusy(false);
    }
}

async function restoreHistory() {

    const response = await api("/api/history");

    const history = response.history || [];

    if (history.length) {

        document.getElementById("chat-messages").replaceChildren();

        history.forEach(turn => {

            addMessage("user", turn.question);

            addMessage("assistant", turn.answer);
        });

    } else {

        welcomeMessage();
    }

    updateMemoryStatus(response.total_turns);
}


// ==========================================
// SYSTEM HEALTH
// ==========================================

async function checkHealth() {

    const status = document.getElementById("system-status");

    try {

        await api("/api/health");

        status.className = "system-status online";

        status.innerHTML =
            '<span class="status-dot"></span><span>System online</span>';

    } catch (error) {

        status.className = "system-status offline";

        status.innerHTML =
            '<span class="status-dot"></span><span>System offline</span>';
    }
}


// ==========================================
// EVENT LISTENERS
// ==========================================

document.getElementById("chat-form").addEventListener(

    "submit",

    event => {

        event.preventDefault();

        sendQuestion(
            document.getElementById("question-input").value
        );
    }
);

document.getElementById("question-input").addEventListener(

    "keydown",

    event => {

        if (
            event.key === "Enter" &&
            !event.shiftKey &&
            !event.isComposing
        ) {

            event.preventDefault();

            sendQuestion(event.target.value);
        }
    }
);

// Event delegation also supports suggestions
// restored after starting a new conversation.

document.getElementById("chat-messages").addEventListener(

    "click",

    event => {

        const button = event.target.closest(".suggestion-btn");

        if (button) {

            sendQuestion(button.dataset.question);
        }
    }
);


// ==========================================
// APPLICATION INITIALIZATION
// ==========================================

async function initialize() {

    setView("workspace");

    setBusy(true);

    loadDashboard();

    checkHealth();

    try {

        await restoreHistory();

    } catch (error) {

        console.error("History restoration failed:", error);

        welcomeMessage();

    } finally {

        setBusy(false);
    }
}

initialize();
