async function submitQuery() {
    const query = document.getElementById("query").value;
    const language = document.getElementById("language").value;
    const responseDiv = document.getElementById("response");

    const res = await fetch("/api/chat/", {  // Relative path to backend
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query, language })
    });
    const data = await res.json();
    responseDiv.innerText = `Language: ${data.language}\n\n${data.response}`;
}

async function loadQuiz() {
    const quizDiv = document.getElementById("quiz");
    const res = await fetch("/api/quiz/questions");  // Relative path
    const questions = await res.json();
    quizDiv.innerHTML = questions.map(q => `
        <div>
            <p>${q.question}</p>
            ${q.options.map(opt => `
                <label><input type="radio" name="q${q.id}" value="${opt}">${opt}</label><br>
            `).join('')}
        </div>
    `).join('');
}

async function submitAnswer() {
    const selected = document.querySelector('input[name="q1"]:checked');
    if (!selected) return;
    const res = await fetch("/api/quiz/validate", {  // Relative path
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question_id: 1, answer: selected.value })
    });
    const data = await res.json();
    document.getElementById("result").innerText = data.correct ? "Correct!" : `Incorrect. ${data.explanation}`;
}

document.addEventListener("DOMContentLoaded", () => {
    if (window.location.pathname.includes("learn.html")) loadQuiz();
});