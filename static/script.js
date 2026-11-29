document.addEventListener("DOMContentLoaded", () => {
    const sections = ["answer", "summary", "quiz", "flashcards", "study-plan"];
    sections.forEach((id) => {
        const rawEl = document.getElementById(`raw-${id}`);
        const targetEl = document.getElementById(`render-${id}`);
        if (rawEl && targetEl && rawEl.value.trim()) {
            targetEl.innerHTML = marked.parse(rawEl.value);
        }
    });

    const tabBtns = document.querySelectorAll(".tab-btn");
    const tabContents = document.querySelectorAll(".tab-content");

    tabBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
            const target = btn.dataset.tab;
            tabBtns.forEach((b) => b.classList.remove("active"));
            tabContents.forEach((c) => c.classList.remove("active"));

            btn.classList.add("active");
            document.getElementById(`tab-${target}`).classList.add("active");
        });
    });

    const form = document.getElementById("study-form");
    const submitBtn = document.getElementById("submit-btn");
    if (form && submitBtn) {
        form.addEventListener("submit", () => {
            submitBtn.disabled = true;
            submitBtn.textContent = "Generating AI Study Kit... Please wait";
        });
    }
});