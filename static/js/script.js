function toggleMenu() {
  const nav = document.getElementById("navMenu");
  if (!nav) {
    return;
  }
  nav.style.display = nav.style.display === "flex" ? "none" : "flex";
}

function filterProjects(type) {
  const projects = document.querySelectorAll(".project");
  projects.forEach((project) => {
    const shouldShow = type === "all" || project.classList.contains(type);
    project.style.display = shouldShow ? "block" : "none";
  });
}

function togglePass(fieldId, trigger) {
  const field = document.getElementById(fieldId);
  if (!field) {
    return;
  }
  const willShow = field.type === "password";
  field.type = willShow ? "text" : "password";

  if (trigger) {
    trigger.setAttribute(
      "aria-label",
      willShow ? "Hide password" : "Show password"
    );
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const timedFeedback = document.querySelectorAll(
    ".message, .form-errors[data-auto-dismiss='true']"
  );

  timedFeedback.forEach((item) => {
    window.setTimeout(() => {
      item.classList.add("is-hiding");
      window.setTimeout(() => {
        item.remove();
      }, 400);
    }, 3500);
  });

  const searchInput = document.getElementById("projectSearch");
  if (!searchInput) {
    return;
  }

  const applyProjectSearch = (term) => {
    const projects = document.querySelectorAll(".project");
    if (!projects.length) {
      return;
    }

    projects.forEach((project) => {
      const content = project.innerText.toLowerCase();
      project.style.display = content.includes(term) ? "block" : "none";
    });
  };

  const initialTerm = searchInput.value.trim().toLowerCase();
  if (initialTerm) {
    applyProjectSearch(initialTerm);
  }

  searchInput.addEventListener("input", (event) => {
    const term = event.target.value.trim().toLowerCase();
    applyProjectSearch(term);
  });
});
