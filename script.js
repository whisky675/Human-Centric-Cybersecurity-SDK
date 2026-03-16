let startTime = null
let clicks = 0
let changes = 0
let newPayee = true

const amountInput = document.getElementById("amount")
const confirmBtn = document.getElementById("confirm")
const riskText = document.getElementById("risk")
const riskBar = document.getElementById("riskbar")

// Start behaviour timer
amountInput.addEventListener("focus", () => {
    startTime = Date.now()
})

// Track input changes (confusion signal)
amountInput.addEventListener("input", () => {
    changes++
})

// Track confirm clicks
confirmBtn.addEventListener("click", () => {

    if (!startTime) {
        riskText.innerHTML = "Enter payment details first."
        return
    }

    clicks++

    const typingTime = (Date.now() - startTime) / 1000
    const amount = parseFloat(amountInput.value) || 0

    fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            typing_time: typingTime,
            clicks: clicks,
            amount: amount,
            changes: changes,
            new_payee: newPayee
        })
    })

    .then(res => res.json())
    .then(data => {

        const score = data.risk_score
        const level = data.risk_level
        const deviation = data.deviation
        const signals = data.signals || []

        // Display risk info
        riskText.innerHTML =
        "Risk Score: " + score +
        " | Level: " + level +
        "<br>Deviation: " + deviation +
        "<br>Signals: " + signals.join(", ")

        // Update risk bar
        riskBar.style.width = (score * 20) + "%"

        if (level === "HIGH") {

            riskText.style.color = "red"
            riskBar.style.background = "red"

        } else if (level === "MEDIUM") {

            riskText.style.color = "orange"
            riskBar.style.background = "orange"

        } else {

            riskText.style.color = "green"
            riskBar.style.background = "green"
        }

    })

    .catch(error => {

        console.error("Error:", error)
        riskText.innerHTML = "Error analyzing behaviour."

    })

})