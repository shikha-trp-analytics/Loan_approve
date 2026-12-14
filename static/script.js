const form = document.getElementById("loanForm");
const resultBox = document.getElementById("result");
const decisionBadge = document.getElementById("decisionBadge");
const decisionText = document.getElementById("decisionText");
const probValue = document.getElementById("probValue");
const probBar = document.getElementById("probBar");

form.addEventListener("submit", async(e) => {
    e.preventDefault();

    const f = e.target;
    const payload = {
        age: parseInt(f.age.value),
        income: parseInt(f.income.value),
        loan_amount: parseInt(f.loan_amount.value),
        loan_term_months: parseInt(f.loan_term_months.value),
        credit_score: parseInt(f.credit_score.value),
        employment_years: parseInt(f.employment_years.value),
        existing_debt: parseInt(f.existing_debt.value),
        dependents: parseInt(f.dependents.value),
        education: f.education.value,
        self_employed: f.self_employed.value
    };

    probBar.style.width = "0%";

    try {
        const res = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        if (!res.ok) throw new Error("Prediction failed");
        const data = await res.json();

        const pct = (data.approval_probability * 100).toFixed(1);

        resultBox.classList.remove("hidden", "approved", "rejected");
        resultBox.classList.add(data.approved ? "approved" : "rejected");

        decisionBadge.textContent = data.approved ? "Approved" : "Rejected";
        decisionText.textContent = data.approved ?
            "Loan Application Approved" :
            "Loan Application Rejected";
        probValue.textContent = `${pct}%`;

        requestAnimationFrame(() => {
            setTimeout(() => {
                probBar.style.width = `${pct}%`;
            }, 60);
        });
    } catch (err) {
        resultBox.classList.remove("hidden", "approved", "rejected");
        decisionBadge.textContent = "Error";
        decisionText.textContent = "Could not fetch prediction";
        probValue.textContent = "—";
        probBar.style.width = "0%";
    }
});