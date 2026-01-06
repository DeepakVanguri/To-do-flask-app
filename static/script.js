console.log("✅ To-Do App Loaded");

window.onload = () => {
    console.info("ℹ Page fully loaded");
};

document.querySelector(".task-form").addEventListener("submit", () => {
    console.log("📝 New task submitted");
});