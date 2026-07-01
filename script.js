// ===============================
// Road Type - Bar Chart
// ===============================

new Chart(document.getElementById("roadChart"), {
    type: "bar",
    data: {
        labels: roadLabels,
        datasets: [{
            label: "Road Types",
            data: roadValues,
            backgroundColor: [
                "#2563EB",
                "#10B981",
                "#F59E0B",
                "#EF4444",
                "#8B5CF6"
            ],
            borderRadius: 8
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false
            }
        }
    }
});


// ===============================
// Traffic Density - Pie Chart
// ===============================

new Chart(document.getElementById("trafficChart"), {
    type: "pie",
    data: {
        labels: trafficLabels,
        datasets: [{
            data: trafficValues,
            backgroundColor: [
                "#22C55E",
                "#F59E0B",
                "#EF4444"
            ]
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: "bottom"
            }
        }
    }
});


// ===============================
// Accident Severity - Doughnut
// ===============================

new Chart(document.getElementById("severityChart"), {
    type: "doughnut",
    data: {
        labels: severityLabels,
        datasets: [{
            data: severityValues,
            backgroundColor: [
                "#3B82F6",
                "#F97316",
                "#DC2626"
            ]
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: "bottom"
            }
        }
    }
});


// ===============================
// Weather Analysis - Bar Chart
// ===============================

new Chart(document.getElementById("weatherChart"), {
    type: "bar",
    data: {
        labels: weatherLabels,
        datasets: [{
            label: "Weather",
            data: weatherValues,
            backgroundColor: "#0EA5E9"
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false
            }
        }
    }
});


// ===============================
// Top Cities - Horizontal Bar
// ===============================

new Chart(document.getElementById("cityChart"), {
    type: "bar",
    data: {
        labels: cityLabels,
        datasets: [{
            label: "Accidents",
            data: cityValues,
            backgroundColor: "#8B5CF6"
        }]
    },
    options: {
        responsive: true,
        indexAxis: "y",
        plugins: {
            legend: {
                display: false
            }
        }
    }
});