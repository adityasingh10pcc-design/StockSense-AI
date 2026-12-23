
// ==========================================
// STOCKSENSE AI - DASHBOARD JAVASCRIPT
// ==========================================

// API endpoints
const STOCKS_API = "/api/stocks/";
const PRICES_API = (id) => `/api/prices/${id}`;
const ML_API = (id) => `/test-ml/${id}`;


// DOM ELEMENTS
const stockSelect = document.getElementById("stockSelect");
const analyzeBtn = document.getElementById("analyzeBtn");
const runPredictionBtn = document.getElementById("runPredictionBtn");

let priceChart = null;


// ==========================================
// INITIALIZATION
// ==========================================

document.addEventListener("DOMContentLoaded", () => {
    showCurrentDate();
    loadStocks();

    analyzeBtn.addEventListener("click", analyzeSelectedStock);
    runPredictionBtn.addEventListener("click", runAIAnalysis);

    if (window.lucide) {
        lucide.createIcons();
    }
});


// ==========================================
// CURRENT DATE
// ==========================================

function showCurrentDate() {
    const dateElement = document.getElementById("currentDate");

    dateElement.textContent = new Date().toLocaleDateString("en-IN", {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"
    });
}


// ==========================================
// API HELPER
// ==========================================

async function fetchJSON(url) {
    const response = await fetch(url);

    if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
    }

    return await response.json();
}


// ==========================================
// LOAD STOCKS
// ==========================================

async function loadStocks() {
    try {
        stockSelect.innerHTML = `<option value="">Loading stocks...</option>`;

        const result = await fetchJSON(STOCKS_API);

        // Supports either an array or an object containing stocks
        const stocks = Array.isArray(result)
            ? result
            : result.stocks || result.data || [];

        if (!stocks.length) {
            throw new Error("No stocks found in the API response.");
        }

        stockSelect.innerHTML = `<option value="">Select a stock</option>`;

        stocks.forEach(stock => {
            const option = document.createElement("option");

            option.value = stock.id;

            const symbol = stock.symbol || stock.ticker || stock.name;
            const name = stock.name || stock.company_name || symbol;

            option.textContent = `${symbol} - ${name}`;

            stockSelect.appendChild(option);
        });

        // Automatically select the first stock
        stockSelect.selectedIndex = 1;

        await analyzeSelectedStock();

    } catch (error) {
        console.error("Stock loading error:", error);

        stockSelect.innerHTML =
            `<option value="">Unable to load stocks</option>`;

        showMessage("Unable to load stocks. Check your Flask API.");
    }
}


// ==========================================
// ANALYZE SELECTED STOCK
// ==========================================

async function analyzeSelectedStock() {
    const stockId = stockSelect.value;

    if (!stockId) {
        showMessage("Please select a stock first.");
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Loading...";

    try {
        await loadHistoricalPrices(stockId);

        resetPredictionMetrics();

    } catch (error) {
        console.error("Stock analysis error:", error);
        showMessage("Unable to load historical stock data.");
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.innerHTML = "✦ Analyze Stock";
    }
}


// ==========================================
// LOAD HISTORICAL PRICES
// ==========================================

async function loadHistoricalPrices(stockId) {
    const result = await fetchJSON(PRICES_API(stockId));

    const records = Array.isArray(result)
        ? result
        : result.prices || result.data || [];

    if (!records.length) {
        throw new Error("No historical price records found.");
    }

    // Sort records by date
    records.sort((a, b) =>
        new Date(a.date) - new Date(b.date)
    );

    updateLatestPrice(records);
    updatePriceChart(records);
    updateMarketTable(records);
}


// ==========================================
// LATEST PRICE
// ==========================================

function updateLatestPrice(records) {
    const latest = records[records.length - 1];

    const close = Number(latest.close ?? latest.close_price);

    document.getElementById("latestPrice").textContent =
        Number.isFinite(close)
            ? formatCurrency(close)
            : "Unavailable";
}


// ==========================================
// PRICE CHART
// ==========================================

function updatePriceChart(records) {
    const canvas = document.getElementById("priceChart");

    const recentRecords = records.slice(-120);

    const labels = recentRecords.map(record => record.date);

    const prices = recentRecords.map(record =>
        Number(record.close ?? record.close_price)
    );

    if (priceChart) {
        priceChart.destroy();
    }

    const context = canvas.getContext("2d");

    const gradient = context.createLinearGradient(0, 0, 0, 300);

    gradient.addColorStop(0, "rgba(124, 108, 255, 0.30)");
    gradient.addColorStop(1, "rgba(124, 108, 255, 0.00)");

    priceChart = new Chart(context, {
        type: "line",

        data: {
            labels: labels,

            datasets: [{
                label: "Closing Price",
                data: prices,

                borderColor: "#9b8cff",
                backgroundColor: gradient,

                borderWidth: 2,
                fill: true,

                tension: 0.35,

                pointRadius: 0,
                pointHoverRadius: 5
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            interaction: {
                intersect: false,
                mode: "index"
            },

            plugins: {
                legend: {
                    display: false
                },

                tooltip: {
                    backgroundColor: "#17243a",
                    titleColor: "#ffffff",
                    bodyColor: "#b8c5dc",
                    padding: 12,

                    callbacks: {
                        label: function(context) {
                            return " ₹ " +
                                Number(context.parsed.y).toLocaleString("en-IN", {
                                    maximumFractionDigits: 2
                                });
                        }
                    }
                }
            },

            scales: {
                x: {
                    grid: {
                        display: false
                    },

                    ticks: {
                        color: "#8292aa",
                        maxTicksLimit: 7
                    }
                },

                y: {
                    grid: {
                        color: "rgba(148, 163, 184, 0.10)"
                    },

                    ticks: {
                        color: "#8292aa",

                        callback: function(value) {
                            return "₹" + value;
                        }
                    }
                }
            }
        }
    });
}


// ==========================================
// RECENT MARKET DATA TABLE
// ==========================================

function updateMarketTable(records) {
    const tableBody = document.getElementById("marketTableBody");

    const recentRecords = [...records].reverse().slice(0, 10);

    tableBody.innerHTML = "";

    recentRecords.forEach(record => {
        const row = document.createElement("tr");

        const values = [
            record.date,
            formatNumber(record.open ?? record.open_price),
            formatNumber(record.high ?? record.high_price),
            formatNumber(record.low ?? record.low_price),
            formatNumber(record.close ?? record.close_price),
            formatNumber(record.volume)
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}


// ==========================================
// RUN MACHINE LEARNING ANALYSIS
// ==========================================

async function runAIAnalysis() {
    const stockId = stockSelect.value;

    if (!stockId) {
        showMessage("Please select a stock first.");
        return;
    }

    runPredictionBtn.disabled = true;
    runPredictionBtn.textContent = "Running AI Model...";

    document.getElementById("directionResult").textContent =
        "Analyzing...";

    document.getElementById("directionDescription").textContent =
        "Evaluating historical data using machine learning.";

    try {
        const result = await fetchJSON(ML_API(stockId));

        displayMLResults(result);

    } catch (error) {
        console.error("ML analysis error:", error);

        document.getElementById("directionResult").textContent =
            "Analysis Failed";

        document.getElementById("directionDescription").textContent =
            error.message;

        showMessage("ML analysis failed. Check the Flask endpoint.");
    } finally {
        runPredictionBtn.disabled = false;
        runPredictionBtn.innerHTML = "⚡ Run AI Analysis";
    }
}


// ==========================================
// DISPLAY ML RESULTS
// ==========================================

function displayMLResults(result) {
    const direction = result.direction_metrics || {};
    const price = result.price_metrics || {};

    const accuracy = Number(direction.accuracy);

    document.getElementById("directionAccuracy").textContent =
        Number.isFinite(accuracy) ? accuracy.toFixed(2) + "%" : "--%";

    document.getElementById("priceMAE").textContent =
        Number.isFinite(Number(price.MAE))
            ? formatCurrency(price.MAE)
            : "Unavailable";

    document.getElementById("priceRMSE").textContent =
        Number.isFinite(Number(price.RMSE))
            ? formatCurrency(price.RMSE)
            : "Unavailable";

    document.getElementById("modelName").textContent =
        direction.model_name || "Machine Learning Model";

    document.getElementById("predictedPrice").textContent =
        "Not available";

    document.getElementById("directionResult").textContent =
        "Evaluation Complete";

    document.getElementById("directionDescription").textContent =
        `Historical test accuracy: ${
            Number.isFinite(accuracy) ? accuracy.toFixed(2) + "%" : "Unavailable"
        }. This is not a live market signal.`;
}


// ==========================================
// RESET METRICS WHEN STOCK CHANGES
// ==========================================

function resetPredictionMetrics() {
    document.getElementById("predictedPrice").textContent = "Not available";
    document.getElementById("directionAccuracy").textContent = "--%";
    document.getElementById("priceMAE").textContent = "₹ --";
    document.getElementById("priceRMSE").textContent = "--";
    document.getElementById("modelName").textContent = "--";

    document.getElementById("directionResult").textContent =
        "Awaiting Analysis";

    document.getElementById("directionDescription").textContent =
        "Run the AI analysis to view historical model evaluation.";
}


// ==========================================
// FORMATTING FUNCTIONS
// ==========================================

function formatCurrency(value) {
    return "₹ " + Number(value).toLocaleString("en-IN", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

function formatNumber(value) {
    if (value === null || value === undefined) {
        return "--";
    }

    return Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: 2
    });
}


// ==========================================
// MESSAGE HELPER
// ==========================================

function showMessage(message) {
    console.warn(message);
    alert(message);
}
