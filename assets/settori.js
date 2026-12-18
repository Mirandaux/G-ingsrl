const filter = document.querySelector('#sector-filter');
const choices = filter.querySelector('select');
const projects = document.querySelectorAll('#incarichi article');

function filterProjects() {
  for (const project of projects) {
    project.hidden = choices.value !== '' && project.dataset.sector !== choices.value;
  }
}
filter.hidden = false;
choices.addEventListener('change', filterProjects);
window.addEventListener('pageshow', filterProjects);
