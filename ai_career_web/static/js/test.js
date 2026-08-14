document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("careerForm");
  if (!form) return;

  form.addEventListener("submit", (e) => {
    const cards = [...document.querySelectorAll(".question-card")];
    const unanswered = cards.find(card => !card.querySelector("input:checked"));

    if (unanswered) {
      e.preventDefault();
      unanswered.scrollIntoView({ behavior: "smooth", block: "center" });
      unanswered.style.background = "#fff8f8";
      setTimeout(() => unanswered.style.background = "", 900);
      alert("아직 답하지 않은 문항이 있어요.");
      return;
    }

    const button = form.querySelector("button");
    button.disabled = true;
    button.innerHTML = "응답을 분석하고 있어요 <span>···</span>";
  });
});
