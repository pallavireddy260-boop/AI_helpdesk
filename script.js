
function setProblem(value) {
    document.getElementById("problem").value = value;
}

async function findSolution() {

    const problem =
        document.getElementById("problem").value.trim();

    const result = document.getElementById("result");
    const solution = document.getElementById("solution");
    const button = document.getElementById("searchBtn");

    if (!problem) {
        alert("Please enter your IT problem!");
        return;
    }

    button.disabled = true;
    button.textContent = "Searching...";

    result.hidden = false;
    solution.textContent = "Finding a solution...";

    try {
        const response = await fetch("/helpdesk", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                problem: problem
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.solution || "Request failed");
        }

        solution.textContent = data.solution;

    } catch (error) {
        solution.textContent =
            "Unable to connect to the helpdesk. Please try again.";

    } finally {
        button.disabled = false;
        button.textContent = "Search";
    }
}

document.getElementById("problem").addEventListener(
    "keydown",
    function(event) {
        if (event.key === "Enter") {
            findSolution();
        }
    }
);
