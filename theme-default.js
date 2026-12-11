// Start in the RC15 dark palette, but honour an explicitly selected light theme.
if (!localStorage.getItem("theme")) {
  document.documentElement.classList.add("dark");
  localStorage.setItem("theme", "dark");
}
